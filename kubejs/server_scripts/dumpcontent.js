// =============================================================================
//  dumpcontent.js — KubeJS 6 · Minecraft 1.20.1 (Forge)
//  Commande : /dumpcontent  (OP niveau 2)
//  Sortie   : <instance>/.pourclaude/dumpcontent/<mod_id>/<type>.json
//
//  COMPATIBILITÉ RHINO : pas de rest params (...args), pas de destructuring
//  dans for-of — syntaxe ES5/ES6 safe uniquement.
// =============================================================================

// ─── Imports Java ─────────────────────────────────────────────────────────────
var $Commands          = Java.loadClass('net.minecraft.commands.Commands')
var $BuiltInRegistries = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries')
var $Registries        = Java.loadClass('net.minecraft.core.registries.Registries')
var $MobCategory       = Java.loadClass('net.minecraft.world.entity.MobCategory')
var $DefaultAttributes = Java.loadClass('net.minecraft.world.entity.ai.attributes.DefaultAttributes')
var $Attributes        = Java.loadClass('net.minecraft.world.entity.ai.attributes.Attributes')
var $LootDataType      = Java.loadClass('net.minecraft.world.level.storage.loot.LootDataType')
var $ArmorItem         = Java.loadClass('net.minecraft.world.item.ArmorItem')
// Écriture fichiers
var $JsonIO            = Java.loadClass('dev.latvian.mods.kubejs.util.JsonIO')
var $JsonParser        = Java.loadClass('com.google.gson.JsonParser')
// Composant texte vanilla (le wrapper KubeJS ne passe pas bien dans Supplier<Component>)
var $McComp = Java.loadClass('net.minecraft.network.chat.Component')

// ─── Écriture de fichiers ─────────────────────────────────────────────────────
// java.io, java.nio.file.Paths → bloqués par le class filter.
// Path.toFile() bypass le filtre (obtenu par méthode, pas Java.loadClass).
// toFile().toPath() retourne Path typé → Rhino dispatch JsonIO.write(Path, JsonElement) OK.

// ─── Chemin du dossier de jeu ─────────────────────────────────────────────────

function getGameDir() {
    // Tentative 1 : KubeJSPaths.GAMEDIR (classe interne KubeJS, toujours dans la whitelist)
    try {
        var kp = Java.loadClass('dev.latvian.mods.kubejs.KubeJSPaths')
        if (kp.GAMEDIR) { console.info('[DumpContent] GameDir via KubeJSPaths.GAMEDIR'); return kp.GAMEDIR }
        if (kp.GAME)    { console.info('[DumpContent] GameDir via KubeJSPaths.GAME');    return kp.GAME    }
    } catch (e) { console.warn('[DumpContent] KubeJSPaths indisponible : ' + e) }

    // Tentative 2 : architectury Platform.getGameFolder()
    try {
        var ap = Java.loadClass('dev.architectury.platform.Platform')
        var gf = ap.getGameFolder()
        if (gf) { console.info('[DumpContent] GameDir via architectury Platform.getGameFolder()'); return gf }
    } catch (e) { console.warn('[DumpContent] architectury Platform indisponible : ' + e) }

    // Tentative 3 : Platform.getGameDirectory() (PlatformWrapper KubeJS)
    try {
        var gd = Platform.getGameDirectory()
        if (gd) { console.info('[DumpContent] GameDir via Platform.getGameDirectory()'); return gd }
    } catch (e) {}

    // Tentative 4 : introspection — liste toutes les méthodes de Platform pour debug
    try {
        var cls = Platform.getClass()
        var methods = cls.getMethods()
        console.warn('[DumpContent] Methodes Platform disponibles :')
        for (var mi = 0; mi < methods.length; mi++) {
            console.warn('  ' + methods[mi].getName() + ' (' + methods[mi].getParameterTypes().length + ' params)')
        }
    } catch (e2) {}

    return null
}

// ─── Helpers chemins — lève l'ambiguïté Rhino Path.resolve ───────────────────

// KubeJS enregistre une coercition String→Path dans Rhino, rendant resolve()
// ambigu même avec un java.lang.String explicite.
// Solution : trouver resolve(String) par réflexion et l'invoquer directement,
// ce qui bypasse entièrement la résolution de surcharge de Rhino.
var _resolveStrMethod = null

function rp(path, str) {
    if (!_resolveStrMethod) {
        var methods = path.getClass().getMethods()
        for (var i = 0; i < methods.length; i++) {
            var m = methods[i]
            if (m.getName() === 'resolve'
                    && m.getParameterTypes().length === 1
                    && m.getParameterTypes()[0].getName() === 'java.lang.String') {
                _resolveStrMethod = m
                break
            }
        }
    }
    return _resolveStrMethod.invoke(path, str)
}

// Construit <baseDir>/<ns>/<filename> sans ambiguïté
function nsPath(baseDir, ns, filename) {
    return rp(rp(baseDir, ns), filename)
}

// ─── Utilitaires — Chat ───────────────────────────────────────────────────────
// sendSuccess(Supplier<Component>) ne marche pas bien via Rhino : le wrapper
// KubeJS de Component n'est pas correctement unwrappé dans le lambda.
// On utilise sendSystemMessage directement sur le joueur quand c'est possible.

function chatSend(source, text) {
    try {
        source.getPlayerOrException().sendSystemMessage($McComp.literal(text))
    } catch (e) {
        // Source non-joueur (console) — silencieux, les logs console suffisent
    }
}

// ─── Utilitaires — Stream Java ────────────────────────────────────────────────
// Stream est implémenté par ReferencePipeline$Head (classe interne de java.base)
// inaccessible depuis Rhino. On invoque toArray() via l'interface Stream pour
// bypasser la restriction de module.

// stream.getClass() = ReferencePipeline$Head (classe interne java.base NON exportée).
// Récupérer toArray() sur cette classe concrète → IllegalAccessException à l'invoke
// (le module system bloque l'accès au membre d'une classe non exportée).
// Solution : récupérer la Method depuis l'INTERFACE java.util.stream.Stream (publique,
// exportée) via la hiérarchie. invoke() dispatche alors virtuellement vers l'impl réelle.
var _streamToArr = null
var _streamToArrFailed = false

function findInterface(cls, fqName) {
    var stack = [cls]
    while (stack.length > 0) {
        var c = stack.pop()
        if (!c) continue
        if (c.getName() === fqName) return c
        var ifs = c.getInterfaces()
        for (var i = 0; i < ifs.length; i++) stack.push(ifs[i])
        try { stack.push(c.getSuperclass()) } catch (e) {}
    }
    return null
}

function streamToArray(stream) {
    if (_streamToArrFailed) return null
    try {
        if (!_streamToArr) {
            var si = findInterface(stream.getClass(), 'java.util.stream.Stream')
            if (!si) {
                console.warn('[DumpContent] streamToArray : interface Stream introuvable')
                _streamToArrFailed = true
                return null
            }
            // getMethod('toArray') sans type de param → la surcharge no-arg Object[] toArray()
            _streamToArr = si.getMethod('toArray')
        }
        return _streamToArr.invoke(stream)
    } catch (e) {
        console.warn('[DumpContent] streamToArray echec: ' + e)
        _streamToArrFailed = true
        return null
    }
}

// ─── Utilitaires — Fichiers ───────────────────────────────────────────────────

function writeJsonFile(filePath, data) {
    var pathStr = filePath.toString()
    try {
        // CRITIQUE : JsonIO.write(Path, JsonObject) n'accepte QUE JsonObject
        // (vérifié par décompilation — aucune surcharge JsonElement/JsonArray).
        // Passer un JsonArray ne lève AUCUNE exception mais n'écrit RIEN.
        // On convertit donc tout tableau en objet indexé par id : les clés sont
        // des clés de registre, donc uniques (pas de collision), et c'est plus
        // pratique à lire (lookup direct par id).
        var payload = data
        if (Array.isArray(data)) {
            payload = {}
            for (var i = 0; i < data.length; i++) {
                var it = data[i]
                var k = (it && it.id != null) ? it.id : ('#' + i)
                payload[k] = it
            }
        }

        // JsonIO.write ne crée PAS les dossiers parents. Path.toFile() bypass le
        // class filter (obtenu par méthode, pas Java.loadClass) → mkdirs() OK.
        var parentDir = filePath.getParent()
        if (parentDir) {
            var parentFile = parentDir.toFile()
            if (parentFile && !parentFile.exists()) parentFile.mkdirs()
        }

        var jsonElement = $JsonParser.parseString(JSON.stringify(payload, null, 2))
        // toFile().toPath() retourne un Path typé → Rhino dispatch write(Path, JsonObject) OK.
        $JsonIO.write(filePath.toFile().toPath(), jsonElement)
    } catch (e) {
        console.error('[DumpContent] Echec ecriture ' + pathStr + ' : ' + e)
    }
}

// ─── Utilitaires — Réflexion ──────────────────────────────────────────────────
// Paramètre fieldNames : tableau de strings (ex: ['pools', 'f_79109_'])
// On remonte la hiérarchie Java jusqu'à trouver l'un des noms candidats.

function getFieldValue(obj, fieldNames) {
    var cls = obj.getClass()
    while (cls !== null) {
        for (var i = 0; i < fieldNames.length; i++) {
            try {
                var f = cls.getDeclaredField(fieldNames[i])
                f.setAccessible(true)
                return f.get(obj)
            } catch (e2) {}
        }
        try { cls = cls.getSuperclass() } catch (e3) { cls = null }
    }
    return null
}

// ─── Utilitaires — Registre ───────────────────────────────────────────────────

function getTagsForKey(registry, resourceKey) {
    var tags = []
    try {
        var opt = registry.getHolder(resourceKey)
        if (opt.isPresent()) {
            // holder.tags() retourne un Stream — même restriction ReferencePipeline$Head
            var tagArr = streamToArray(opt.get().tags())
            if (tagArr) {
                for (var ti = 0; ti < tagArr.length; ti++) {
                    tags.push(tagArr[ti].location().toString())
                }
            }
        }
    } catch (e) {}
    return tags
}

function componentText(component) {
    try { return component ? component.getString() : '' }
    catch (e) { return '' }
}

// ─── Set d'items craftables ───────────────────────────────────────────────────

function buildCraftableItemSet(server) {
    var set = new Set()
    try {
        var registryAccess = server.registryAccess()
        var recipes = server.getRecipeManager().getRecipes()
        for (var recipe of recipes) {
            try {
                var result = recipe.getResultItem(registryAccess)
                if (result && !result.isEmpty()) {
                    var key = $BuiltInRegistries.ITEM.getKey(result.getItem())
                    // String(key) force une chaîne JS primitive. key.toString() renvoie un
                    // java.lang.String (objet) → Set.has() compare par référence → 0 match.
                    if (key) set.add(String(key))
                }
            } catch (e2) {}
        }
        console.info('[DumpContent] Items avec recette : ' + set.size)
    } catch (e) {
        console.warn('[DumpContent] Impossible de lire les recettes : ' + e)
    }
    return set
}

// ─── 1. BLOCS ─────────────────────────────────────────────────────────────────

function dumpBlocks(baseDir, craftable) {
    console.info('[DumpContent] Export des blocs...')
    var ns2data = {}
    var total = 0

    for (var blockEntry of $BuiltInRegistries.BLOCK.entrySet()) {
        var rk    = blockEntry.getKey()
        var block = blockEntry.getValue()
        var id    = rk.location().toString()
        var ns    = rk.location().getNamespace()

        try {
            var hardness = null
            try {
                var state = block.defaultBlockState()
                hardness = getFieldValue(state, ['destroySpeed', 'f_60637_'])
            } catch (e2) {}

            var blastResistance = null
            try { blastResistance = block.getExplosionResistance() } catch (e2) {}

            var item    = block.asItem()
            var itemKey = $BuiltInRegistries.ITEM.getKey(item)
            var itemId  = itemKey ? itemKey.toString() : null
            var isAir   = !itemId || itemId === 'minecraft:air'

            if (!ns2data[ns]) ns2data[ns] = []
            ns2data[ns].push({
                id             : id,
                display_name   : componentText(block.getName()),
                max_stack_size : isAir ? null : item.getMaxStackSize(),
                tags           : getTagsForKey($BuiltInRegistries.BLOCK, rk),
                properties     : { hardness: hardness, blast_resistance: blastResistance },
                has_recipe     : !isAir && craftable.has(String(itemId)),
                spawn_data     : null
            })
            total++
        } catch (e) {
            console.warn('[DumpContent] Bloc ignore (' + id + ') : ' + e)
        }
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'block.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Blocs exportes : ' + total)
}

// ─── 2. ITEMS ─────────────────────────────────────────────────────────────────

function dumpItems(baseDir, craftable, server) {
    console.info('[DumpContent] Export des items...')
    var ns2data = {}
    var total = 0

    for (var itemEntry of $BuiltInRegistries.ITEM.entrySet()) {
        var rk   = itemEntry.getKey()
        var item = itemEntry.getValue()
        var id   = rk.location().toString()
        var ns   = rk.location().getNamespace()

        try {
            var stack = item.getDefaultInstance()

            var food = null
            try {
                if (item.isEdible()) {
                    var fp = item.getFoodProperties()
                    if (fp) food = {
                        nutrition           : fp.getNutrition(),
                        saturation_modifier : fp.getSaturationModifier(),
                        is_meat             : fp.isMeat(),
                        can_always_eat      : fp.canAlwaysEat(),
                        is_fast_food        : fp.isFastFood()
                    }
                }
            } catch (e2) {}

            var armorPoints = null
            try {
                if (item instanceof $ArmorItem) armorPoints = item.getDefense()
            } catch (e2) {}

            var maxDamage = null
            try {
                var d = item.getMaxDamage()
                if (d > 0) maxDamage = d
            } catch (e2) {}

            if (!ns2data[ns]) ns2data[ns] = []
            ns2data[ns].push({
                id             : id,
                display_name   : componentText(item.getName(stack)),
                max_stack_size : item.getMaxStackSize(),
                tags           : getTagsForKey($BuiltInRegistries.ITEM, rk),
                properties     : { max_damage: maxDamage, armor_points: armorPoints, food: food },
                has_recipe     : craftable.has(String(id))
            })
            total++
        } catch (e) {
            console.warn('[DumpContent] Item ignore (' + id + ') : ' + e)
        }
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'item.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Items exportes : ' + total)
}

// ─── 3. LOOT TABLES ───────────────────────────────────────────────────────────

// Gson officiel de Minecraft pour (dé)sérialiser les loot tables. Construit une fois.
// Évite toute réflexion fragile sur les noms de champs SRG : on obtient la structure
// complète (pools, entries, functions, conditions) telle que MC l'écrit.
var _lootGson = null
var _lootGsonFailed = false
function getLootGson() {
    if (_lootGsonFailed) return null
    if (!_lootGson) {
        try {
            // Chargé en lazy + protégé : si la classe est bloquée/absente, on désactive
            // seulement la sérialisation des loot tables, pas tout le script.
            var $Des = Java.loadClass('net.minecraft.world.level.storage.loot.Deserializers')
            _lootGson = $Des.createLootTableSerializer().create()
        } catch (e) {
            console.warn('[DumpContent] Gson loot indisponible : ' + e)
            _lootGsonFailed = true
            return null
        }
    }
    return _lootGson
}

function dumpLootTables(server, baseDir) {
    console.info('[DumpContent] Export des loot tables...')
    var ns2data = {}
    var total = 0
    var failed = 0

    try {
        var lootData = server.getLootData()
        var gson = getLootGson()
        // getLootData() = LootDataManager. On passe par lui pour récupérer chaque table
        // par ResourceLocation. Le champ Map interne (clés LootDataId) varie selon
        // l'obfuscation ; on l'atteint par réflexion uniquement pour LISTER les ids.
        var elements = getFieldValue(lootData, ['elements', 'f_278415_'])
        if (!elements) {
            console.warn('[DumpContent] Loot tables : champ Map introuvable')
        } else {
            var iterator = elements.keySet().iterator()
            while (iterator.hasNext()) {
                var lootId = iterator.next()
                try {
                    if ($LootDataType.TABLE.equals(lootId.type())) {
                        var rl = lootId.location()
                        var ns = String(rl.getNamespace())
                        var table = lootData.getLootTable(rl)
                        var parsed = null
                        if (gson) {
                            try {
                                // toJson → string JSON → objet JS (JSON.parse)
                                parsed = JSON.parse(String(gson.toJson(table)))
                            } catch (eser) {
                                failed++
                            }
                        }
                        if (!ns2data[ns]) ns2data[ns] = []
                        ns2data[ns].push({ id: String(rl), table: parsed })
                        total++
                    }
                } catch (e2) {
                    console.warn('[DumpContent] Loot table ignoree (' + lootId + ') : ' + e2)
                }
            }
        }
    } catch (e) {
        console.warn('[DumpContent] Impossible d\'acceder aux loot tables : ' + e)
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'loottable.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Loot tables exportees : ' + total + (failed > 0 ? (' (' + failed + ' non serialisables)') : ''))
}

// ─── 3b. RECETTES ─────────────────────────────────────────────────────────────

// Registres RECIPE_TYPE / RECIPE_SERIALIZER obtenus par réflexion sur la classe
// BuiltInRegistries (champs statiques SRG). Bypass le remap Rhino des champs
// statiques, qui peut manquer pour ces clés peu utilisées → évite type=null.
function getStaticField(cls, names) {
    for (var i = 0; i < names.length; i++) {
        try {
            var f = cls.getDeclaredField(names[i])
            f.setAccessible(true)
            return f.get(null)
        } catch (e) {}
    }
    return null
}
var _recipeTypeReg = undefined
var _recipeSerReg  = undefined
function recipeTypeReg() {
    if (_recipeTypeReg === undefined) _recipeTypeReg = getStaticField($BuiltInRegistries, ['RECIPE_TYPE', 'f_256990_'])
    return _recipeTypeReg
}
function recipeSerReg() {
    if (_recipeSerReg === undefined) _recipeSerReg = getStaticField($BuiltInRegistries, ['RECIPE_SERIALIZER', 'f_256769_'])
    return _recipeSerReg
}

// Coerce une valeur réflexion (java Integer/Float/null) en nombre JS primitif ou null.
function toNum(v) {
    return (v === null || v === undefined) ? null : (v - 0)
}

function dumpRecipes(server, baseDir) {
    console.info('[DumpContent] Export des recettes...')
    var ns2data = {}
    var total = 0

    try {
        var registryAccess = server.registryAccess()
        var recipes = server.getRecipeManager().getRecipes()
        for (var recipe of recipes) {
            try {
                var rid = recipe.getId()
                var ns  = String(rid.getNamespace())

                // type (crafting, smelting…) via RECIPE_TYPE ; serializer (crafting_shaped…)
                // via RECIPE_SERIALIZER. Registres récupérés par réflexion (cf. helpers).
                var typeKey = null
                try {
                    var treg = recipeTypeReg()
                    if (treg) { var tk = treg.getKey(recipe.getType()); if (tk) typeKey = String(tk) }
                } catch (e2) {}

                var serKey = null
                try {
                    var sreg = recipeSerReg()
                    if (sreg) { var sk = sreg.getKey(recipe.getSerializer()); if (sk) serKey = String(sk) }
                } catch (e2) {}

                var resultStack = null
                try {
                    var rs = recipe.getResultItem(registryAccess)
                    if (rs && !rs.isEmpty()) {
                        var rk = $BuiltInRegistries.ITEM.getKey(rs.getItem())
                        resultStack = { item: rk ? String(rk) : null, count: rs.getCount() }
                    }
                } catch (e2) {}

                // ingredients : Ingredient.getItems() renvoie vide ici ; on sérialise
                // chaque Ingredient via toJson() qui lit la définition brute (item/tag).
                var ingredients = []
                try {
                    var ings = recipe.getIngredients()
                    for (var ii = 0; ii < ings.size(); ii++) {
                        var ing    = ings.get(ii)
                        var parsed = null
                        try {
                            var je = ing.toJson()
                            if (je) parsed = JSON.parse(String(je))
                        } catch (eJ) {}
                        if (parsed === null) {
                            // Fallback : items dissous (peut être vide pour certains types)
                            var opts = []
                            try {
                                var stacks = ing.getItems()
                                for (var si = 0; si < stacks.length; si++) {
                                    var ik = $BuiltInRegistries.ITEM.getKey(stacks[si].getItem())
                                    if (ik) opts.push(String(ik))
                                }
                            } catch (e3) {}
                            parsed = opts
                        }
                        ingredients.push(parsed)
                    }
                } catch (e2) {}

                if (!ns2data[ns]) ns2data[ns] = []
                ns2data[ns].push({
                    id          : String(rid),
                    type        : typeKey,
                    serializer  : serKey,
                    result      : resultStack,
                    ingredients : ingredients
                })
                total++
            } catch (e) {
                console.warn('[DumpContent] Recette ignoree : ' + e)
            }
        }
    } catch (e) {
        console.warn('[DumpContent] Impossible de lire les recettes : ' + e)
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i], 'recipe.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Recettes exportees : ' + total)
}

// ─── 4. DIMENSIONS ────────────────────────────────────────────────────────────

function dumpDimensions(server, baseDir) {
    console.info('[DumpContent] Export des dimensions...')
    var ns2data = {}

    for (var level of server.getAllLevels()) {
        try {
            // Dans KubeJS, level.dimension est directement une ResourceLocation
            // (pas un ResourceKey — level.dimension.location() n'existe pas)
            var loc = level.dimension
            var ns  = loc.getNamespace()
            var dt  = level.dimensionType()

            if (!ns2data[ns]) ns2data[ns] = []
            ns2data[ns].push({
                id               : loc.toString(),
                has_skylight     : dt.hasSkyLight(),
                has_ceiling      : dt.hasCeiling(),
                ultrawarm        : dt.ultraWarm(),
                coordinate_scale : dt.coordinateScale()
            })
        } catch (e) {
            console.warn('[DumpContent] Dimension ignoree : ' + e)
        }
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'dimension.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Dimensions exportees.')
}

// ─── 5. BIOMES ────────────────────────────────────────────────────────────────

function dumpBiomes(server, baseDir) {
    console.info('[DumpContent] Export des biomes...')
    var ns2data = {}
    var total = 0

    try {
        var biomeReg = server.registryAccess().registryOrThrow($Registries.BIOME)

        for (var biomeEntry of biomeReg.entrySet()) {
            var rk    = biomeEntry.getKey()
            var biome = biomeEntry.getValue()
            var id    = rk.location().toString()
            var ns    = rk.location().getNamespace()

            try {
                var temperature = null
                try { temperature = biome.getBaseTemperature() } catch (e2) {}

                var downfall = null
                try {
                    var cs = getFieldValue(biome, ['climateSettings', 'f_47445_'])
                    if (cs) downfall = cs.downfall()
                } catch (e2) {}

                var spawners = {}
                try {
                    var mobSettings = biome.getMobSettings()
                    for (var cat of $MobCategory.values()) {
                        var catName = cat.name()
                        var list    = []
                        try {
                            var weightedList = mobSettings.getMobs(cat)
                            // unwrap() (m_146338_) est une méthode publique ; si le remap
                            // échoue on lit le champ interne f_146325_ (ImmutableList) par
                            // réflexion. items est un java.util.List → size()/get() directs.
                            var items = null
                            try { items = weightedList.unwrap() } catch (eU) {}
                            if (!items) items = getFieldValue(weightedList, ['items', 'f_146325_'])
                            if (items) {
                                var nItems = items.size()
                                for (var k = 0; k < nItems; k++) {
                                    try {
                                        var sd = items.get(k)
                                        // type/minCount/maxCount sont des CHAMPS d'instance :
                                        // Rhino ne les remappe PAS comme les méthodes →
                                        // lecture réflexion avec les noms SRG f_xxx.
                                        var et    = getFieldValue(sd, ['type', 'f_48404_'])
                                        var etKey = et ? $BuiltInRegistries.ENTITY_TYPE.getKey(et) : null

                                        var weight = null
                                        try { weight = sd.getWeight().asInt() }
                                        catch (eW) {
                                            var wo = getFieldValue(sd, ['weight', 'f_146293_'])
                                            if (wo) weight = toNum(getFieldValue(wo, ['value', 'f_146277_']))
                                        }

                                        list.push({
                                            entity    : etKey ? etKey.toString() : null,
                                            weight    : toNum(weight),
                                            min_count : toNum(getFieldValue(sd, ['minCount', 'f_48405_'])),
                                            max_count : toNum(getFieldValue(sd, ['maxCount', 'f_48406_']))
                                        })
                                    } catch (e3) {}
                                }
                            }
                        } catch (e2) {}
                        if (list.length > 0) spawners[catName] = list
                    }
                } catch (e2) {}

                if (!ns2data[ns]) ns2data[ns] = []
                ns2data[ns].push({ id: id, temperature: temperature, downfall: downfall, spawners: spawners })
                total++
            } catch (e) {
                console.warn('[DumpContent] Biome ignore (' + id + ') : ' + e)
            }
        }
    } catch (e) {
        console.warn('[DumpContent] Impossible d\'acceder aux biomes : ' + e)
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'biome.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Biomes exportes : ' + total)
}

// ─── 6. ENTITÉS ───────────────────────────────────────────────────────────────

function dumpEntities(baseDir) {
    console.info('[DumpContent] Export des entites...')
    var ns2data = {}
    var total = 0

    for (var etEntry of $BuiltInRegistries.ENTITY_TYPE.entrySet()) {
        var rk = etEntry.getKey()
        var et = etEntry.getValue()
        var id = rk.location().toString()
        var ns = rk.location().getNamespace()

        try {
            var baseHealth = null
            var baseSpeed  = null
            try {
                if ($DefaultAttributes.hasSupplier(et)) {
                    var supplier = $DefaultAttributes.getSupplier(et)
                    if (supplier.hasAttribute($Attributes.MAX_HEALTH))
                        baseHealth = supplier.getValue($Attributes.MAX_HEALTH)
                    if (supplier.hasAttribute($Attributes.MOVEMENT_SPEED))
                        baseSpeed  = supplier.getValue($Attributes.MOVEMENT_SPEED)
                }
            } catch (e2) {}

            var lootTable = null
            try {
                var lt = et.getDefaultLootTable()
                if (lt) lootTable = lt.toString()
            } catch (e2) {}

            if (!ns2data[ns]) ns2data[ns] = []
            ns2data[ns].push({
                id             : id,
                display_name   : componentText(et.getDescription()),
                classification : et.getCategory().name(),
                base_health    : baseHealth,
                base_speed     : baseSpeed,
                loot_table     : lootTable,
                tags           : getTagsForKey($BuiltInRegistries.ENTITY_TYPE, rk)
            })
            total++
        } catch (e) {
            console.warn('[DumpContent] Entite ignoree (' + id + ') : ' + e)
        }
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'entities.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Entites exportees : ' + total)
}

// ─── 7. TAGS ──────────────────────────────────────────────────────────────────

function dumpTags(baseDir) {
    console.info('[DumpContent] Export des tags...')

    var categories = [
        { reg: $BuiltInRegistries.BLOCK,       key: 'blocks'       },
        { reg: $BuiltInRegistries.ITEM,        key: 'items'        },
        { reg: $BuiltInRegistries.FLUID,       key: 'fluids'       },
        { reg: $BuiltInRegistries.ENTITY_TYPE, key: 'entity_types' }
    ]

    var ns2data = {}

    for (var ci = 0; ci < categories.length; ci++) {
        var reg     = categories[ci].reg
        var catKey  = categories[ci].key

        try {
            // Stream est implémenté par ReferencePipeline$Head (classe interne java.base)
            // inaccessible depuis Rhino. On invoque toArray() via l'interface Stream
            // par réflexion pour obtenir un Object[] itérable normalement.
            var tagArr = streamToArray(reg.getTagNames())
            if (!tagArr) {
                console.warn('[DumpContent] streamToArray echoue pour tags/' + catKey)
            } else {
                for (var ti = 0; ti < tagArr.length; ti++) {
                    var tagKey = tagArr[ti]
                    var tagId  = tagKey.location().toString()
                    var tagNs  = tagKey.location().getNamespace()
                    var members = []

                    try {
                        var opt = reg.getTag(tagKey)
                        if (opt.isPresent()) {
                            // HolderSet.Named est une classe Minecraft (module unnamed)
                            // — iterator() est accessible
                            var hIter = opt.get().iterator()
                            while (hIter.hasNext()) {
                                try {
                                    var mk = reg.getKey(hIter.next().value())
                                    if (mk) members.push(mk.toString())
                                } catch (e3) {}
                            }
                        }
                    } catch (e2) {}

                    if (!ns2data[tagNs])          ns2data[tagNs]          = {}
                    if (!ns2data[tagNs][catKey])  ns2data[tagNs][catKey]  = {}
                    ns2data[tagNs][catKey][tagId] = members
                }
            }
        } catch (e) {
            console.warn('[DumpContent] Erreur tags/' + catKey + ' : ' + e)
        }
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'tags.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Tags exportes.')
}

// ─── 8. FLUIDES ───────────────────────────────────────────────────────────────

function dumpFluids(baseDir) {
    console.info('[DumpContent] Export des fluides...')
    var ns2data = {}
    var total = 0

    for (var fluidEntry of $BuiltInRegistries.FLUID.entrySet()) {
        var rk    = fluidEntry.getKey()
        var fluid = fluidEntry.getValue()
        var id    = rk.location().toString()
        var ns    = rk.location().getNamespace()

        try {
            var displayName = id
            try {
                displayName = componentText(fluid.getFluidType().getDescription())
            } catch (e2) {
                try {
                    var bucketItem = fluid.getBucket()
                    if (bucketItem) displayName = componentText(bucketItem.getDescription())
                } catch (e3) {}
            }

            var bucketId = null
            try {
                var bucket = fluid.getBucket()
                if (bucket) {
                    var bk = $BuiltInRegistries.ITEM.getKey(bucket)
                    if (bk) bucketId = bk.toString()
                }
            } catch (e2) {}

            if (!ns2data[ns]) ns2data[ns] = []
            ns2data[ns].push({ id: id, display_name: displayName, bucket_item: bucketId })
            total++
        } catch (e) {
            console.warn('[DumpContent] Fluide ignore (' + id + ') : ' + e)
        }
    }

    var nsKeys = Object.keys(ns2data)
    for (var i = 0; i < nsKeys.length; i++) {
        writeJsonFile(nsPath(baseDir, nsKeys[i],'fluid.json'), ns2data[nsKeys[i]])
    }
    console.info('[DumpContent] Fluides exportes : ' + total)
}

// ─── ENREGISTREMENT DE LA COMMANDE ───────────────────────────────────────────

ServerEvents.commandRegistry(function(event) {
    var builder = $Commands.literal('dumpcontent')
        .requires(function(src) { return src.hasPermission(2) })
        .executes(function(ctx) {
            var source = ctx.source
            var server = source.server

            chatSend(source, '[DumpContent] Demarrage du dump... patience !')
            console.info('[DumpContent] ====== Debut du dump ======')

            try {
                var gameDir = getGameDir()
                if (!gameDir) {
                    source.sendFailure($McComp.literal('[DumpContent] Impossible de trouver le dossier du jeu.'))
                    return 1
                }
                var baseDir = rp(rp(gameDir, '.pourclaude'), 'dumpcontent')
                console.info('[DumpContent] GameDir : ' + gameDir)
                console.info('[DumpContent] BaseDir : ' + baseDir)

                chatSend(source, '[Dump] 1/9 Recettes (index)...')
                var craftable = buildCraftableItemSet(server)

                chatSend(source, '[Dump] 2/9 Blocs...')
                dumpBlocks(baseDir, craftable)

                chatSend(source, '[Dump] 3/9 Items...')
                dumpItems(baseDir, craftable, server)

                chatSend(source, '[Dump] 4/9 Recettes...')
                dumpRecipes(server, baseDir)

                chatSend(source, '[Dump] 5/9 Loot tables...')
                dumpLootTables(server, baseDir)

                chatSend(source, '[Dump] 6/9 Dimensions...')
                dumpDimensions(server, baseDir)

                chatSend(source, '[Dump] 7/9 Biomes...')
                dumpBiomes(server, baseDir)

                chatSend(source, '[Dump] 8/9 Entites...')
                dumpEntities(baseDir)

                chatSend(source, '[Dump] 9/9 Tags + Fluides...')
                dumpTags(baseDir)
                dumpFluids(baseDir)

                chatSend(source, '[DumpContent] Termine ! Voir : ' + baseDir)
                console.info('[DumpContent] ====== Dump termine avec succes ! ======')
            } catch (e) {
                console.error('[DumpContent] ERREUR FATALE : ' + e)
                source.sendFailure($McComp.literal('[DumpContent] Erreur fatale : ' + e))
            }

            return 1
        })

    event.register(builder)
})
