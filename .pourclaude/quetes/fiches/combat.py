"""Combat : armes, armures, mobs hostiles, boss et bestiaire (préfixe cb_, ids de chapitre combat_*).

Apparitions vérifiées dans les jars (biome_modifier, structures, procédures d'apparition) et dans config/ :
- Born in Chaos : la famille Pumpkinhead n'apparaît qu'autour d'Halloween (test de date) : pas de quête.
- Born in Chaos : Krampus, Lifestealer et Missionnaire après environ 10 jours, Cauchemar après environ 3 jours.
"""
from fiche import chapter, quest as q

SOURCES = [
    # butin de créatures ou de boss (tables de butin des jars)
    *['born_in_chaos_v1:' + n for n in (
        'pieceofdarkmetal', 'dark_rod', 'monster_skin', 'seedof_chaos', 'dark_upgrade', 'spider_mandible',
        'shattered_skull', 'nightmare_claw', 'nightmare_stalker_skull', 'fangofthe_hound_leader',
        'orbofthe_summoner', 'ethereal_spirit', 'spiny_shell', 'permafrost_shard', 'krampus_horn',
        'lifestealer_skull', 'death_totem', 'spiritual_guide_sombrero_helmet')],
    *['arphex:' + n for n in (
        'chitin', 'necrotic_fang', 'burning_glands', 'venomous_appendage', 'mangled_spider_flesh',
        'antenna', 'giant_spinneret', 'abyssal_shard', 'void_geode_shard')],
    # tombe du Tourmenteur : donné par le code du mod, pas par une table de butin (texte de l'objet)
    'arphex:core_of_eternal_suffering',
    *['mowziesmobs:' + n for n in (
        'wrought_helmet', 'wrought_axe', 'sol_visage', 'ice_crystal', 'naga_fang', 'earthrend_gauntlet',
        'captured_grottol', 'umvuthana_mask_fury', 'foliaath_seed', 'bluff_rod', 'elokosa_paw_full', 'glowing_jelly')],
    *['mutantmonsters:' + n for n in (
        'hulk_hammer', 'creeper_shard', 'endersoul_hand', 'mutant_skeleton_skull', 'mutant_skeleton_rib',
        'mutant_skeleton_limb', 'mutant_skeleton_shoulder_pad', 'mutant_skeleton_pelvis')],
    *['monsterexpansion:' + n for n in (
        'monster_hardbone', 'ignathos_hide', 'ignathos_feather', 'ignathos_talon', 'ignathos_beak',
        'catalytic_ignition_crop', 'rhyza_fur', 'rhyza_scale', 'rhyza_claw', 'rhyza_carapace', 'rhyza_gleam_core',
        'serrated_sharpclaw', 'rakoth_carapace', 'sedimentary_scarp_shell', 'rakoth_underplate', 'rakoth_horn',
        'bedrock_core', 'leivekilth_armorplate', 'leivekilth_rimepelt', 'leivekilth_tusk', 'hoarfrost_shard',
        'deepfreeze_gland', 'skrythe_armorplate', 'skrythe_wing_membrane', 'skrythe_frill',
        'vocal_resonance_fold')],
    *['illagerinvasion:' + n for n in (
        'illusionary_dust', 'unusual_dust', 'platinum_chunk', 'primal_essence')],
    'monsterplus:crystal_shard',
    *['alexsmobs:' + n for n in (
        'bear_fur', 'raccoon_tail', 'crocodile_scute', 'roadrunner_feather', 'rattlesnake_rattle', 'moose_antler',
        'bison_fur', 'kangaroo_hide', 'emu_feather', 'shark_tooth', 'serrated_shark_tooth', 'lost_tentacle',
        'cachalot_whale_tooth', 'ambergris', 'mosquito_proboscis', 'soul_heart', 'straddlite', 'guster_eye',
        'void_worm_mandible', 'void_worm_eye', 'mysterious_worm', 'froststalker_horn', 'elastic_tendon',
        'dropbear_claw')],
    # armes forgées dans la Forge / Forge du Nether de Mega's Arms (interface propre au mod, pas de recette lue)
    *['megasarms:' + n for n in (
        'golden_rapier', 'copper_longsword', 'iron_katana', 'iron_halberd', 'iron_war_hammer', 'steel_zweihander',
        'steel_longsword', 'netherite_nodachi', 'netherite_halberd')],
    # butin : Elder Guardian, Warden, Noyés, bastions, Évocateurs, Wither squelettes, dragon, cités de l'End
    'minecraft:netherite_upgrade_smithing_template', 'minecraft:trident', 'minecraft:totem_of_undying',
]


def born(n):
    return 'born_in_chaos_v1:' + n


def arp(n):
    return 'arphex:' + n


def mow(n):
    return 'mowziesmobs:' + n


def mut(n):
    return 'mutantmonsters:' + n


def mx(n):
    return 'monsterexpansion:' + n


def ill(n):
    return 'illagerinvasion:' + n


def ale(n):
    return 'alexsmobs:' + n


def mega(n):
    return 'megasarms:' + n


def mc(n):
    return 'minecraft:' + n


def it(name, n=1):
    return ('item', name if ':' in name else mc(name), n)


def kill(entity, n=1):
    return ('kill', entity if ':' in entity else mc(entity), n)


def adv(name):
    return ('advancement', name)


# ---------------------------------------------------------------- 1. armes de base
ARMES = [
    q('cb_armes_debut', '', 'p', ('check',), ('Prendre les armes', 'To Arms'),
      ("Les Comptoirs engagent des lames avant des ouvriers. Commence par de quoi frapper, parer et tirer : les nuits du pack sont bien plus peuplées que d'habitude.",
       "The Trading Posts hire blades before workers. Start with something to hit, block and shoot: this pack's nights are far more crowded than usual."),
      icon=mc('iron_sword')),
    q('cb_armes_epee', 'cb_armes_debut', 'p', it('iron_sword'), ("L'épée de fer", 'Iron Sword'),
      ("Deux lingots de fer et un bâton. Attends la fin de la recharge avant de frapper : un coup plein vaut trois coups précipités.",
       "Two iron ingots and a stick. Wait for the cooldown before striking: one full hit beats three rushed ones.")),
    q('cb_armes_bouclier', 'cb_armes_debut', 'n', it('shield'), ('Le bouclier', 'Shield'),
      ("Six planches et un lingot de fer. Maintiens le clic droit pour parer flèches et coups : contre les squelettes, il change tout.",
       "Six planks and one iron ingot. Hold right-click to block arrows and blows: against skeletons it changes everything.")),
    q('cb_armes_arc', 'cb_armes_debut', 'p', [it('bow'), it('arrow', 32)], ("L'arc", 'Bow'),
      ("Trois fils et trois bâtons. Les flèches demandent silex, bâton et plume. Indispensable contre tout ce qui explose.",
       "Three strings and three sticks. Arrows need flint, stick and feather. A must against anything that explodes.")),
    q('cb_armes_armure', 'cb_armes_epee', 'p', [it('iron_helmet'), it('iron_chestplate'), it('iron_leggings'), it('iron_boots')],
      ("L'armure de fer", 'Iron Armor'),
      ("Vingt-quatre lingots pour la panoplie. C'est le minimum avant d'aller chercher les ennuis.",
       "Twenty-four ingots for the full set. The bare minimum before looking for trouble.")),
    q('cb_armes_arbalete', 'cb_armes_arc', 'p', it('crossbow'), ("L'arbalète", 'Crossbow'),
      ("Bâtons, fils, lingot de fer et crochet. Lente à charger mais frappe fort, et on la garde armée.",
       "Sticks, strings, an iron ingot and a tripwire hook. Slow to load but hard-hitting, and it stays cocked.")),
    q('cb_armes_pomme', 'cb_armes_bouclier', 'n', it('golden_apple', 2), ('Les pommes dorées', 'Golden Apples'),
      ("Une pomme entourée de huit lingots d'or : absorption et régénération. La trousse de secours du chasseur.",
       "An apple ringed with eight gold ingots: absorption and regeneration. The hunter's first aid kit.")),
    q('cb_armes_fleches', 'cb_armes_arbalete', 'p', it('spectral_arrow', 16), ('Flèches spectrales', 'Spectral Arrows'),
      ("Poudre de pierre lumineuse autour d'une flèche : la cible brille à travers les murs. Parfait contre les fuyards.",
       "Glowstone dust around an arrow: the target glows through walls. Great against runners.")),
    q('cb_armes_diamant', 'cb_armes_armure', 'n', it('diamond_sword'), ("L'épée de diamant", 'Diamond Sword'),
      ("Deux diamants. Première vraie arme contre les élites, et la base de bien des lames à venir.",
       "Two diamonds. Your first real weapon against elites, and the base of many blades to come.")),
    q('cb_armes_enchant', 'cb_armes_diamant', 'n', it('enchanting_table'), ("La table d'enchant", 'Enchanting Table'),
      ("Livre, diamants et obsidienne. Entourée de bibliothèques, elle donne Tranchant, Protection et Puissance.",
       "Book, diamonds and obsidian. Surrounded by bookshelves it grants Sharpness, Protection and Power.")),
    q('cb_armes_enclume', 'cb_armes_enchant', 'p', it('anvil'), ("L'enclume", 'Anvil'),
      ("Blocs et lingots de fer. Elle répare ton équipement et fusionne les enchantements de deux pièces.",
       "Iron blocks and ingots. It repairs your gear and merges enchantments.")),
    q('cb_armes_veteran', 'cb_armes_pomme cb_armes_fleches', 'g', [('stat', 'minecraft:mob_kills', 150)],
      ('Lame éprouvée', 'Seasoned Blade'),
      ("150 créatures abattues. Les Comptoirs commencent à retenir ton nom : les chapitres de chasse t'attendent.",
       "150 creatures slain. The Trading Posts are learning your name: the hunting chapters await."),
      icon=mc('diamond_sword')),
]

GRID_ARMES = '''
.     bouclier pomme  .        veteran
debut epee     armure diamant  enchant  enclume
.     arc      arbalete fleches
'''

# ---------------------------------------------------------------- 2. la nuit
NUIT = [
    q('cb_nuit_debut', '', 'p', ('check',), ('La nuit tombe', 'Nightfall'),
      ("Tout ce qui rôde dans le noir laisse quelque chose d'utile derrière lui. Éclaire ta base, puis va te servir.",
       "Everything lurking in the dark leaves something useful behind. Light your base, then go collect."),
      icon=mc('torch')),
    q('cb_nuit_zombie', 'cb_nuit_debut', 'p', kill('zombie', 15), ('Les zombies', 'Zombies'),
      ("Le tout-venant de la nuit. Leur chair nourrit les loups, et les villageois clercs l'achètent.",
       "The night's rank and file. Their flesh feeds wolves, and cleric villagers buy it."), icon=mc('rotten_flesh')),
    q('cb_nuit_squelette', 'cb_nuit_debut', 'p', kill('skeleton', 15), ('Les squelettes', 'Skeletons'),
      ("Avance derrière ton bouclier ou utilise le décor. Os pour la poudre d'os, flèches gratuites.",
       "Advance behind your shield or use cover. Bones for bone meal, free arrows."), icon=mc('bone')),
    q('cb_nuit_araignee', 'cb_nuit_debut', 'p', kill('spider', 10), ('Les araignées', 'Spiders'),
      ("Elles grimpent : un rebord en surplomb les arrête. Le fil sert aux arcs et aux lignes.",
       "They climb: an overhang stops them. String is for bows and rods."), icon=mc('string')),
    q('cb_nuit_creeper', 'cb_nuit_debut', 'p', kill('creeper', 10), ('Les creepers', 'Creepers'),
      ("Frappe, recule, recommence. Leur poudre alimente fusées, dynamite et, plus tard, les munitions.",
       "Hit, back off, repeat. Their powder feeds rockets, TNT and later ammunition."), icon=mc('gunpowder')),
    q('cb_nuit_sorciere', 'cb_nuit_zombie', 'n', kill('witch', 3), ('Les sorcières', 'Witches'),
      ("Dans les marais et la nuit un peu partout. Approche vite : elles se soignent. Redstone, pierre lumineuse et fioles.",
       "In swamps and anywhere at night. Close in fast: they heal. Redstone, glowstone and bottles."), icon=mc('glass_bottle')),
    q('cb_nuit_enderman', 'cb_nuit_squelette', 'n', kill('enderman', 8), ('Les endermen', 'Endermen'),
      ("Regarde leurs pieds, pas leurs yeux. Leurs perles ouvrent la route de l'End.",
       "Watch their feet, not their eyes. Their pearls open the road to the End."), icon=mc('ender_pearl')),
    q('cb_nuit_noye', 'cb_nuit_araignee', 'p', kill('drowned', 10), ('Les noyés', 'Drowned'),
      ("Rivières et océans. Ils laissent du cuivre, et certains tiennent un trident.",
       "Rivers and oceans. They drop copper, and some wield a trident."), icon=mc('copper_ingot')),
    q('cb_nuit_trident', 'cb_nuit_noye', 'g', it('trident'), ('Le trident', 'Trident'),
      ("Seuls les noyés qui en tiennent un peuvent le lâcher, rarement. Loyauté le fait revenir, Propulsion te fait voler sous la pluie.",
       "Only drowned holding one can drop it, rarely. Loyalty brings it back, Riptide flings you in the rain.")),
    q('cb_nuit_slime', 'cb_nuit_creeper', 'p', kill('slime', 10), ('Les slimes', 'Slimes'),
      ("Marais de pleine lune, ou certaines zones souterraines. Les boules collantes servent aux pistons et à la mécanique.",
       "Full-moon swamps or certain underground spots. Slimeballs make sticky pistons and machinery."), icon=mc('slime_ball')),
    q('cb_nuit_phantom', 'cb_nuit_sorciere', 'p', kill('phantom', 5), ('Les phantoms', 'Phantoms'),
      ("Ils viennent quand tu refuses de dormir plusieurs nuits. Leur membrane répare les élytres.",
       "They come when you skip sleep for several nights. Their membrane repairs elytra."), icon=mc('phantom_membrane')),
    q('cb_nuit_perles', 'cb_nuit_enderman', 'n', it('ender_eye', 12), ("Les yeux de l'Ender", 'Eyes of Ender'),
      ("Perle plus poudre de Blaze. Ils indiquent le bastion enfoui et remplissent son portail : douze suffisent.",
       "Pearl plus blaze powder. They point to the stronghold and fill its portal: twelve are enough.")),
    q('cb_nuit_cave', 'cb_nuit_slime', 'n', kill('cave_spider', 10), ('Araignées des mines', 'Cave Spiders'),
      ("Dans les mines abandonnées, autour de leur générateur. Leur morsure empoisonne : prends du lait.",
       "In abandoned mineshafts, around their spawner. Their bite poisons: bring milk."), icon=mc('fermented_spider_eye')),
    q('cb_nuit_bilan', 'cb_nuit_phantom cb_nuit_trident cb_nuit_perles cb_nuit_cave', 'g', [('stat', 'minecraft:mob_kills', 500)],
      ('Veilleur de nuit', 'Night Warden'),
      ("500 victimes. La surface n'a plus grand-chose à t'apprendre : les créatures des mods, si.",
       "500 kills. The vanilla surface has little left to teach you: modded creatures do."), icon=mc('totem_of_undying')),
]

GRID_NUIT = '''
.     zombie    sorciere phantom
.     squelette enderman perles
debut .         .        .        bilan
.     araignee  noye     trident
.     creeper   slime    cave
'''

# ---------------------------------------------------------------- 3. Mega's Arms
FORGE = [
    q('cb_forge_marteau', '', 'p', it(mega('wooden_smithing_hammer')), ('Le marteau de bois', 'Wooden Hammer'),
      ("Mega's Arms ajoute des armes historiques, chacune avec sa garde. Tout commence par un marteau : cinq planches et deux bâtons.",
       "Mega's Arms adds historical weapons, each with its own guard. It starts with a hammer: five planks and two sticks.")),
    q('cb_forge_etabli', 'cb_forge_marteau', 'n', it(mega('workbench_block')), ("L'établi d'armes", 'Weapon Workbench'),
      ("Bûches, silex et bâton. On y fabrique toutes les armes en bois, marteau en main.",
       "Logs, flint and a stick. Make every wooden weapon here, hammer in hand.")),
    q('cb_forge_poignee', 'cb_forge_etabli', 'p', it(mega('handle'), 4), ('Les poignées', 'Handles'),
      ("Deux bâtons et du cuir. Beaucoup d'armes en demandent, et le cuir se teint.",
       "Two sticks and leather. Many weapons need them, and the leather can be dyed.")),
    q('cb_forge_parade', 'cb_forge_etabli', 'n', adv('megasarms:b_parry_any'), ('La parade', 'The Parry'),
      ("Bloque juste avant l'impact : la parade réduit les dégâts sans user la garde. Entraîne-toi avec une lame de bois.",
       "Block just before impact: a parry cuts damage without wearing down guard. Practise with a wooden blade."),
      icon=mega('wooden_longsword')),
    q('cb_forge_forge', 'cb_forge_poignee', 'g', it(mega('forge_block')), ('La forge', 'The Forge'),
      ("Fer, bloc de fer, seau d'eau, établi et fourneau. On y forge l'or, le cuivre et le fer, chacun avec le bon marteau.",
       "Iron, an iron block, a water bucket, the workbench and a furnace. Forge gold, copper and iron, each with the right hammer.")),
    q('cb_forge_cuivre_m', 'cb_forge_forge', 'p', it(mega('copper_smithing_hammer')), ('Marteau de cuivre', 'Copper Hammer'),
      ("Avec lui, la forge travaille l'or.", "With it, the forge works gold.")),
    q('cb_forge_rapiere', 'cb_forge_cuivre_m', 'p', it(mega('golden_rapier')), ("La rapière d'or", 'Golden Rapier'),
      ("Première arme forgée : rapide et élégante, mais fragile.", "Your first forged weapon: quick and elegant, but fragile.")),
    q('cb_forge_fer_m', 'cb_forge_cuivre_m', 'p', it(mega('iron_smithing_hammer')), ('Le marteau de fer', 'Iron Hammer'),
      ("Avec lui, la forge travaille le cuivre.", "With it, the forge works copper.")),
    q('cb_forge_longue', 'cb_forge_fer_m', 'p', it(mega('copper_longsword')), ('Épée longue', 'Longsword'),
      ("Une épée longue de cuivre : allonge et garde correctes, à deux mains d'esprit.",
       "A copper longsword: decent reach and guard.")),
    q('cb_forge_acier', 'cb_forge_forge', 'n', it(mega('steel_ingot'), 12), ("L'acier", 'Steel'),
      ("La charge d'acier (fer, deux charbons de bois, argile) se cuit au haut fourneau. Le métal des armes sérieuses.",
       "Steel charge (iron, two charcoal, clay) is smelted in a blast furnace. The metal of serious weapons.")),
    q('cb_forge_acier_m', 'cb_forge_acier cb_forge_fer_m', 'n', it(mega('steel_smithing_hammer')), ("Le marteau d'acier", 'Steel Hammer'),
      ("Cinq lingots d'acier. Il permet enfin de forger les armes de fer.", "Five steel ingots. Now you can forge iron weapons.")),
    q('cb_forge_katana', 'cb_forge_acier_m', 'n', [it(mega('iron_katana')), it(mega('iron_halberd'))],
      ('Katana et hallebarde', 'Katana and Halberd'),
      ("La lame pour la vitesse, l'arme d'hast pour l'allonge. Les armes à chance de saignement épuisent les vivants, pas les morts-vivants.",
       "A blade for speed, a polearm for reach. Bleeding weapons wear down the living, not the undead.")),
    q('cb_forge_nether', 'cb_forge_acier', 'g', it(mega('nether_forge_block')), ('La forge du Nether', 'Nether Forge'),
      ("Briques rouges du Nether, bloc d'acier, bâton de Blaze, forge et haut fourneau. Elle travaille l'acier et la netherite.",
       "Red nether bricks, a steel block, a blaze rod, the forge and a blast furnace. It works steel and netherite.")),
    q('cb_forge_diamant_m', 'cb_forge_nether', 'p', it(mega('diamond_smithing_hammer')), ('Marteau de diamant', 'Diamond Hammer'),
      ("Nécessaire pour forger les armes d'acier.", "Required to forge steel weapons.")),
    q('cb_forge_zweihander', 'cb_forge_diamant_m', 'n', [it(mega('steel_zweihander'))], ('La zweihänder', 'Zweihander'),
      ("L'immense épée à deux mains : coups lents, dégâts énormes.", "The huge two-handed sword: slow swings, enormous damage.")),
    q('cb_forge_netherite_m', 'cb_forge_diamant_m', 'n', it(mega('netherite_smithing_hammer')), ('Marteau de netherite', 'Netherite Hammer'),
      ("Gabarit de netherite, marteau de diamant et lingot. Le dernier marteau.",
       "Netherite template, diamond hammer and ingot. The last hammer.")),
    q('cb_forge_maitre', 'cb_forge_netherite_m cb_forge_zweihander', 'f', it(mega('netherite_nodachi')), ('Le grand nodachi', 'Netherite Nodachi'),
      ("Le sommet de la forge des Skyzer : un sabre long de netherite. Peu de choses survivent à son arc.",
       "The summit of Skyzer smithing: a netherite nodachi. Little survives its sweep.")),
]

GRID_FORGE = '''
marteau etabli parade   .         .
.       .      poignee  forge     cuivre_m rapiere
.       .      .        .         .        fer_m     longue
.       .      .        .         acier    .         acier_m katana
.       .      .        .         .        nether    diamant_m zweihander
.       .      .        .         .        .         .         netherite_m maitre
'''

# ---------------------------------------------------------------- 4. armures
ARMURES = [
    q('cb_armure_debut', '', 'p', ('check',), ("L'armurerie", 'The Armoury'),
      ("Une bonne armure fait la différence entre une chasse et une sépulture. Du diamant à la netherite, puis aux tenues des commandos.",
       "Good armor is the difference between a hunt and a grave. From diamond to netherite, then commando gear."),
      icon=mc('diamond_chestplate')),
    q('cb_armure_casque', 'cb_armure_debut', 'p', [it('diamond_helmet'), it('diamond_boots')], ('Casque et bottes', 'Helmet and Boots'),
      ("Neuf diamants. Chute amortie pour les bottes, Respiration pour le casque : enchante-les.",
       "Nine diamonds. Feather Falling on boots, Respiration on the helmet: enchant them.")),
    q('cb_armure_torse', 'cb_armure_debut', 'n', [it('diamond_chestplate'), it('diamond_leggings')], ('Plastron et jambes', 'Chest and Legs'),
      ("Quinze diamants. La moitié de ta protection est là.", "Fifteen diamonds. Half your protection is here.")),
    q('cb_armure_gabarit', 'cb_armure_torse', 'n', it('netherite_upgrade_smithing_template'), ('Le gabarit', 'The Template'),
      ("Dans les coffres des bastions. Duplique-le avec sept diamants et de la roche du Nether avant de l'utiliser.",
       "Found in bastion chests. Duplicate it with seven diamonds and netherrack before using it.")),
    q('cb_armure_debris', 'cb_armure_torse', 'n', it('netherite_ingot', 4), ('La netherite', 'Netherite'),
      ("Débris antiques au plus profond du Nether : quatre débris cuits et quatre lingots d'or font un lingot.",
       "Ancient debris deep in the Nether: four smelted scraps and four gold ingots make one ingot.")),
    q('cb_armure_nether_torse', 'cb_armure_gabarit cb_armure_debris', 'g', [it('netherite_chestplate'), it('netherite_leggings')],
      ('Netherite : torse', 'Netherite Body'),
      ("Forge à la table de forgeron. Résistance au recul et objets qui flottent dans la lave.",
       "Upgrade at the smithing table. Knockback resistance and items that float on lava.")),
    q('cb_armure_nether_reste', 'cb_armure_gabarit cb_armure_debris cb_armure_casque', 'n', [it('netherite_helmet'), it('netherite_boots')],
      ('Netherite : extrémités', 'Netherite Rest'),
      ("Complète la panoplie. C'est la base de toutes les armures d'élite du pack.",
       "Complete the set. It is the base of every elite armor in the pack.")),
    q('cb_armure_lame', 'cb_armure_gabarit cb_armure_debris', 'n', it('netherite_sword'), ('Lame de netherite', 'Netherite Blade'),
      ("La meilleure épée vanilla, et l'ingrédient de certaines lames maudites.",
       "The best vanilla sword, and an ingredient of some cursed blades.")),
    q('cb_armure_totem', 'cb_armure_debut', 'n', it('totem_of_undying'), ("Totem d'immortalité", 'Totem of Undying'),
      ("Les Évocateurs des manoirs et des raids le laissent tomber. En main, il annule une mort.",
       "Evokers from mansions and raids drop it. Held in hand, it cancels one death.")),
    q('cb_armure_elytres', 'cb_armure_totem', 'g', it('elytra'), ('Les élytres', 'Elytra'),
      ("Dans le navire d'une cité de l'End. La mobilité aérienne change toutes les chasses.",
       "In an End city ship. Aerial mobility changes every hunt.")),
    q('cb_armure_pilote', 'cb_armure_nether_reste', 'n', it('zrikons_military_armor:pilot_suite_helmet'), ('Casque de pilote', 'Pilot Helmet'),
      ("Zrikon's Military Armor : un casque de netherite, un lingot de fer et du verre teinté à la table de forgeron.",
       "Zrikon's Military Armor: a netherite helmet, an iron ingot and tinted glass at the smithing table.")),
    q('cb_armure_specops', 'cb_armure_nether_torse', 'n', it('zrikons_military_armor:spec_ops_full_chestplate'), ('Tenue des commandos', 'Spec Ops Vest'),
      ("Plastron de netherite, lingot de fer et laine verte. Des variantes noire et blanche (hiver) existent.",
       "Netherite chestplate, iron ingot and green wool. Black and white (winter) variants exist.")),
    q('cb_armure_nuit', 'cb_armure_pilote', 'p', it('zrikons_military_armor:spec_ops_full_helmet'), ('Vision nocturne', 'Night Vision'),
      ("Le casque complet des commandos donne la vision nocturne, activée depuis le menu de l'armure (touche dédiée).",
       "The full spec ops helmet grants night vision, toggled from the armor menu (dedicated key).")),
    q('cb_armure_ultime', 'cb_armure_nuit cb_armure_specops', 'g', [('xp', 30)], ('Soldat accompli', 'Full Soldier'),
      ("Équipé et enchanté : atteins le niveau 30 pour les meilleurs enchantements.",
       "Geared up: reach level 30 for the best enchantments."), icon=mc('experience_bottle')),
]

GRID_ARMURES = '''
.     casque .       nether_reste pilote nuit ultime
debut torse  gabarit nether_torse specops
.     .      debris  lame
.     totem  elytres
'''

# ---------------------------------------------------------------- 5. épreuves vanilla
EPREUVES = [
    q('cb_boss_debut', '', 'p', ('check',), ('Les grandes épreuves', 'Great Trials'),
      ("Avant les monstres des mods, ceux que les Skyzer eux-mêmes redoutaient : Nether, abysses et End.",
       "Before the modded monsters, the ones even the Skyzer feared: Nether, depths and End."), icon=mc('wither_skeleton_skull')),
    q('cb_boss_nether', 'cb_boss_debut', 'p', ('dimension', mc('the_nether')), ('Le Nether', 'The Nether'),
      ("Dix blocs d'obsidienne et un briquet. Porte au moins une pièce d'or pour calmer les piglins.",
       "Ten obsidian and a flint and steel. Wear one gold piece to calm piglins."), icon=mc('obsidian')),
    q('cb_boss_forteresse', 'cb_boss_nether', 'p', ('structure', mc('fortress')), ('La forteresse', 'The Fortress'),
      ("Blazes et squelettes du Wither s'y concentrent.", "Blazes and wither skeletons gather there."), icon=mc('nether_bricks')),
    q('cb_boss_blaze', 'cb_boss_forteresse', 'p', it('blaze_rod', 8), ('Les bâtons de Blaze', 'Blaze Rods'),
      ("Alambics, poudre pour les yeux de l'Ender, et quantité de machines.",
       "Brewing stands, eyes of ender and many machines.")),
    q('cb_boss_ghast', 'cb_boss_nether', 'p', kill('ghast', 3), ('Les ghasts', 'Ghasts'),
      ("Renvoie leur boule de feu d'un coup, ou tire à l'arc. La larme sert à la régénération.",
       "Punch their fireball back, or use a bow. Tears brew regeneration."), icon=mc('ghast_tear')),
    q('cb_boss_wsq', 'cb_boss_forteresse', 'n', it('wither_skeleton_skull', 3), ('Les trois crânes', 'Three Skulls'),
      ("Rares sur les squelettes du Wither : Butin III aide beaucoup. Il en faut trois.",
       "Rare from wither skeletons: Looting III helps a lot. You need three.")),
    q('cb_boss_wither', 'cb_boss_wsq cb_boss_blaze', 'g', kill('wither'), ('Le Wither', 'The Wither'),
      ("Crânes sur du sable des âmes en T. Invoque-le loin de chez toi, sous terre : il détruit tout.",
       "Skulls on a T of soul sand. Summon it far from home, underground: it destroys everything."), icon=mc('nether_star')),
    q('cb_boss_balise', 'cb_boss_wither', 'p', it('beacon'), ('La balise', 'Beacon'),
      ("Étoile du Nether, obsidienne et verre : des effets permanents autour d'une pyramide.",
       "Nether star, obsidian and glass: permanent effects around a pyramid.")),
    q('cb_boss_monument', 'cb_boss_debut', 'n', ('structure', mc('monument')), ('Le monument', 'Ocean Monument'),
      ("Une cité noyée gardée par des gardiens. Apporte respiration aquatique.",
       "A drowned city held by guardians. Bring water breathing."), icon=mc('prismarine')),
    q('cb_boss_elder', 'cb_boss_monument', 'n', kill('elder_guardian', 3), ('Les Anciens Gardiens', 'Elder Guardians'),
      ("Trois par monument. Ils lassent tes bras : bois du lait. Ils laissent des éponges et un gabarit d'armure.",
       "Three per monument. They tire your arms: drink milk. They leave sponges and an armor trim."), icon=mc('wet_sponge')),
    q('cb_boss_cite', 'cb_boss_debut', 'n', ('structure', mc('ancient_city')), ('La cité antique', 'Ancient City'),
      ("Au plus profond, dans le noir profond. Avance accroupi, la laine étouffe tes pas.",
       "Deep below, in the deep dark. Sneak, wool muffles your steps."), icon=mc('sculk_shrieker')),
    q('cb_boss_warden', 'cb_boss_cite', 'g', kill('warden'), ('Le Warden', 'The Warden'),
      ("Rien ne t'y oblige, et il n'offre presque rien. Aveugle, il traque le son et l'odeur : frappe de loin, depuis une hauteur.",
       "Nothing forces you to, and it offers little. Blind, it hunts by sound and smell: strike from afar and above."),
      icon=mc('sculk_catalyst')),
    q('cb_boss_end', 'cb_boss_blaze', 'n', ('structure', mc('stronghold')), ("La route de l'End", 'Road to the End'),
      ("Trouve le bastion enfoui avec les yeux de l'Ender, et emporte des flèches et de l'eau.",
       "Find the stronghold with eyes of ender, and bring arrows and water."), icon=mc('end_stone')),
    q('cb_boss_dragon', 'cb_boss_end', 'f', kill('ender_dragon'), ("Le dragon de l'End", 'Ender Dragon'),
      ("Brise d'abord les cristaux. Quand il tombe, les portes des cités de l'End s'ouvrent.",
       "Break the crystals first. When it falls, the End city gateways open."), icon=mc('dragon_head')),
]

GRID_EPREUVES = '''
.     nether     forteresse blaze  end      dragon
.     .          ghast      wsq    wither   balise
debut monument   elder
.     cite       warden
'''

# ---------------------------------------------------------------- 6. illageois
ILLAGEOIS = [
    q('cb_ill_debut', '', 'p', ('check',), ('Les renégats', 'The Renegades'),
      ("Les illageois pillent les Comptoirs. Illager Invasion leur a donné de nouveaux métiers, du bourreau à l'invocateur.",
       "Illagers raid the Trading Posts. Illager Invasion gives them new trades, from brute to invoker."), icon=mc('crossbow')),
    q('cb_ill_pillard', 'cb_ill_debut', 'p', kill('pillager', 8), ('Les pillards', 'Pillagers'),
      ("Patrouilles et avant-postes. Tuer un capitaine te donne le Mauvais Présage : gare au prochain village.",
       "Patrols and outposts. Killing a captain gives Bad Omen: beware of the next village."), icon=mc('crossbow')),
    q('cb_ill_avantposte', 'cb_ill_pillard', 'p', ('structure', mc('pillager_outpost')), ("L'avant-poste", 'Outpost'),
      ("La tour de guet des pillards, avec son butin.", "The pillagers' watchtower, with its loot."), icon=mc('dark_oak_log')),
    q('cb_ill_marauder', 'cb_ill_avantposte', 'p', kill(ill('marauder'), 3), ('Les maraudeurs', 'Marauders'),
      ("Fantassins à la hache, plus nombreux lors des raids.", "Axe infantry, common in raids."), icon=mc('iron_axe')),
    q('cb_ill_basher', 'cb_ill_debut', 'p', kill(ill('basher'), 3), ('Les briseurs', 'Bashers'),
      ("Ils avancent derrière un bouclier : contourne-les ou frappe quand ils le baissent.",
       "They advance behind a shield: flank them or strike when it drops."), icon=mc('shield')),
    q('cb_ill_tour', 'cb_ill_debut', 'n', ('structure', ill('illusioner_tower')), ("La tour d'illusion", 'Illusioner Tower'),
      ("La tour des illusionnistes, qui se dédoublent et aveuglent.",
       "Tower of illusioners, who clone themselves and blind you."), icon=mc('ender_eye')),
    q('cb_ill_illusion', 'cb_ill_tour', 'p', it(ill('illusionary_dust'), 4), ('Poussière illusoire', 'Illusionary Dust'),
      ("Laissée par les illusionnistes.", "Dropped by illusioners.")),
    q('cb_ill_hutte', 'cb_ill_debut', 'p', ('structure', ill('sorcerer_hut')), ('La hutte', 'Sorcerer Hut'),
      ("Petites huttes assez communes, habitées par un sorcier.", "Fairly common small huts, home to a sorcerer."), icon=mc('bookshelf')),
    q('cb_ill_sorcier', 'cb_ill_hutte', 'p', it(ill('unusual_dust'), 2), ('Poussière étrange', 'Unusual Dust'),
      ("Les sorciers la laissent.", "Sorcerers drop it.")),
    q('cb_ill_gemme', 'cb_ill_illusion cb_ill_sorcier', 'n', it(ill('hallowed_gem')), ('Gemme sacrée', 'Hallowed Gem'),
      ("Quatre éclats d'améthyste, un diamant et les deux poussières.", "Four amethyst shards, a diamond and both dusts.")),
    q('cb_ill_cor', 'cb_ill_gemme', 'n', it(ill('horn_of_sight')), ('Le cor de vision', 'Horn of Sight'),
      ("Gemme sacrée, or et corne de chèvre : il sonne l'alerte contre les ennemis cachés.",
       "Hallowed gem, gold and a goat horn: it sounds the alarm on hidden foes.")),
    q('cb_ill_raid', 'cb_ill_marauder cb_ill_basher', 'g', adv('minecraft:adventure/hero_of_the_village'), ('Héros du village', 'Village Hero'),
      ("Déclenche un raid avec Mauvais Présage et gagne-le. Les nouveaux illageois y prennent part.",
       "Trigger a raid with Bad Omen and win it. The new illagers join in."), icon=mc('emerald')),
    q('cb_ill_manoir', 'cb_ill_raid', 'g', ('structure', mc('mansion')), ('Le manoir', 'Woodland Mansion'),
      ("Dans les forêts sombres, loin du point de départ. C'est là que se cache l'invocateur.",
       "In dark forests far from spawn. The invoker hides there."), icon=mc('dark_oak_planks')),
    q('cb_ill_invocateur', 'cb_ill_manoir', 'g', kill(ill('invoker')), ("L'invocateur", 'The Invoker'),
      ("250 points de vie, crocs, vexs et téléportation. Le plus dangereux des illageois.",
       "250 health, fangs, vexes and teleports. The deadliest illager."), icon=mc('totem_of_undying')),
    q('cb_ill_table', 'cb_ill_invocateur', 'n', it(ill('imbuing_table')), ("La table d'imprégnation", 'Imbuing Table'),
      ("Essence primordiale de l'invocateur, cuivre, chêne noir et fiole d'expérience.",
       "Primal essence from the invoker, copper, dark oak and a bottle o' enchanting.")),
]

GRID_ILLAGEOIS = '''
.     pillard avantposte marauder raid   manoir invocateur table
.     basher
debut tour    illusion   .        .
.     hutte   sorcier    gemme    cor
'''

# ---------------------------------------------------------------- 7. zombies variés
ZOMBIES = [
    q('cb_zomb_debut', '', 'p', ('check',), ("L'épidémie", 'The Outbreak'),
      ("La Sève corrompue a modelé les morts selon leur terre. Chaque biome a sa variante, et des contaminés en tenue rôdent partout la nuit.",
       "Corrupted Sap shaped the dead to their land. Every biome has its variant, and uniformed infected roam everywhere at night."),
      icon=mc('rotten_flesh')),
    q('cb_zomb_desert', 'cb_zomb_debut', 'p', kill('zombie_variants:desert_zombie', 3), ('Zombies du désert', 'Desert Zombies'),
      ("Dans les déserts.", "In deserts."), icon=mc('sand')),
    q('cb_zomb_savane', 'cb_zomb_desert', 'p', kill('zombie_variants:savanna_zombie', 3), ('Zombies des savanes', 'Savanna Zombies'),
      ("Sous les acacias.", "Under the acacias."), icon=mc('acacia_log')),
    q('cb_zomb_gel', 'cb_zomb_savane', 'p', kill('zombie_variants:frozen_zombie', 3), ('Zombies gelés', 'Frozen Zombies'),
      ("Plaines et pics enneigés.", "Snowy plains and peaks."), icon=mc('snow_block')),
    q('cb_zomb_jungle', 'cb_zomb_debut', 'p', kill('zombie_variants:jungle_zombie', 3), ('Zombies de jungle', 'Jungle Zombies'),
      ("Dans les jungles.", "In jungles."), icon=mc('jungle_log')),
    q('cb_zomb_marais', 'cb_zomb_jungle', 'p', kill('zombie_variants:swamp_zombie', 3), ('Zombies des marais', 'Swamp Zombies'),
      ("Dans les marais. Monster Plus y ajoute aussi son Monstre des marais.",
       "In swamps. Monster Plus adds its own Swamp Monster there."), icon=mc('lily_pad')),
    q('cb_zomb_grotte', 'cb_zomb_marais', 'p', kill('zombie_variants:cave_zombie', 3), ('Zombies des grottes', 'Cave Zombies'),
      ("Sous la surface.", "Below the surface."), icon=mc('deepslate')),
    q('cb_zomb_rampant', 'cb_zomb_debut', 'p', kill('eggszombies:crawler_zombie', 5), ('Les rampants', 'Crawlers'),
      ("Petits et bas : regarde le sol.", "Small and low: watch the ground."), icon=mc('bone_meal')),
    q('cb_zomb_ecorche', 'cb_zomb_rampant', 'p', kill('eggszombies:flayed_zombie', 5), ('Les écorchés', 'The Flayed'),
      ("Fragiles mais laids.", "Fragile but ugly."), icon=mc('bone')),
    q('cb_zomb_vomisseur', 'cb_zomb_ecorche', 'p', kill('eggszombies:puker_zombie', 5), ('Les vomisseurs', 'Pukers'),
      ("Ils laissent des boules visqueuses : garde tes distances.", "They leave slimeballs: keep your distance."), icon=mc('slime_ball')),
    q('cb_zomb_pompier', 'cb_zomb_debut', 'p', kill('eggszombies:firefighter_zombie', 5), ('Les pompiers', 'Firefighters'),
      ("Anciens secours devenus dangers.", "Former rescuers, now threats."), icon=mc('water_bucket')),
    q('cb_zomb_hazmat', 'cb_zomb_pompier', 'p', kill('eggszombies:hazmat_zombie', 5), ('Les combinaisons', 'Hazmats'),
      ("Ils laissent des fioles vides.", "They drop empty bottles."), icon=mc('glass_bottle')),
    q('cb_zomb_emeutier', 'cb_zomb_hazmat', 'n', kill('eggszombies:riot_zombie', 5), ('Les émeutiers', 'Riot Zombies'),
      ("En tenue anti-émeute, plus résistants.", "In riot gear, tougher."), icon=mc('iron_nugget')),
    q('cb_zomb_soldat', 'cb_zomb_emeutier', 'n', kill('eggszombies:military_zombie', 5), ('Les soldats', 'Soldiers'),
      ("Cinquante points de vie, et du fer en butin.", "Fifty health, and iron as loot."), icon=mc('iron_ingot')),
    q('cb_zomb_fonceur', 'cb_zomb_vomisseur', 'n', kill('eggszombies:rusher_zombie', 5), ('Les fonceurs', 'Rushers'),
      ("Rapides et coriaces. Bouclier levé avant le choc.", "Fast and tough. Raise your shield before impact."), icon=mc('iron_boots')),
    q('cb_zomb_molosse', 'cb_zomb_fonceur', 'p', kill('eggszombies:bulldog_zombie', 5), ('Les molosses', 'Bulldogs'),
      ("Trapus et nerveux.", "Stocky and nervous."), icon=mc('leather')),
    q('cb_zomb_bilan', 'cb_zomb_gel cb_zomb_grotte cb_zomb_soldat cb_zomb_molosse', 'g', [kill('zombie', 100)],
      ('Fin de la quarantaine', 'Quarantine Over'),
      ("Cent zombies ordinaires de plus. Les Comptoirs brûlent leurs registres de quarantaine.",
       "A hundred ordinary zombies more. The Trading Posts burn their quarantine ledgers."), icon=mc('golden_apple')),
]

GRID_ZOMBIES = '''
.     desert   savane  gel
.     jungle   marais  grotte
debut rampant  ecorche vomisseur fonceur molosse bilan
.     pompier  hazmat  emeutier  soldat
'''

# ---------------------------------------------------------------- 8. Born in Chaos : la horde
CHAOS = [
    q('cb_chaos_debut', '', 'p', ('check',), ('Nés du chaos', 'Born in Chaos'),
      ("Born in Chaos peuple la nuit de créatures maudites. Beaucoup laissent des fragments de métal sombre : c'est lui qu'il te faut.",
       "Born in Chaos fills the night with cursed creatures. Many leave dark metal fragments: that is what you want."),
      icon=born('pieceofdarkmetal')),
    q('cb_chaos_pourri', 'cb_chaos_debut', 'p', kill(born('decaying_zombie'), 5), ('Zombies pourris', 'Decaying Zombies'),
      ("Les plus communs. De leur cadavre sortent parfois des asticots.", "The most common. Maggots sometimes crawl out."), icon=mc('rotten_flesh')),
    q('cb_chaos_squelette', 'cb_chaos_debut', 'p', kill(born('decrepit_skeleton'), 5), ('Squelettes décrépits', 'Decrepit Skeletons'),
      ("Ils laissent des crânes brisés, ingrédient de plusieurs bâtons.", "They drop shattered skulls, used in several staves."), icon=born('shattered_skull')),
    q('cb_chaos_porte', 'cb_chaos_pourri', 'p', kill(born('door_knight'), 3), ('Zombies à la porte', 'Door Zombies'),
      ("La porte leur sert de bouclier : prends-les par le côté.", "The door is their shield: hit them from the side."), icon=mc('iron_door')),
    q('cb_chaos_bucheron', 'cb_chaos_porte', 'p', kill(born('zombie_lumberjack'), 3), ('Bûcherons morts', 'Dead Lumberjacks'),
      ("Ils laissent du bois et parfois leur hache à fendre.", "They drop wood and sometimes their splitting axe."), icon=mc('oak_log')),
    q('cb_chaos_limier', 'cb_chaos_squelette', 'n', kill(born('dread_hound'), 5), ('Limiers effroyables', 'Dread Hounds'),
      ("Rapides et en meute. Leur peau de monstre fait les armures sombres.", "Fast pack hunters. Their monster skin makes dark armor."), icon=born('monster_skin')),
    q('cb_chaos_alpha', 'cb_chaos_limier', 'n', kill(born('dire_hound_leader')), ('Chef de meute', 'Pack Leader'),
      ("100 points de vie, et des crocs pour le piège à mâchoires.", "100 health, and fangs for the hound trap."), icon=born('fangofthe_hound_leader')),
    q('cb_chaos_piege', 'cb_chaos_alpha', 'p', it(born('hound_trap'), 2), ('Le piège à limiers', 'Hound Trap'),
      ("Crocs du chef, plaque de pression lourde et fer. Pose-le autour de chez toi.",
       "Leader fangs, a heavy pressure plate and iron. Ring your base with it.")),
    q('cb_chaos_crabe', 'cb_chaos_debut', 'p', kill(born('thornshell_crab'), 4), ('Crabes épineux', 'Thorn Crabs'),
      ("Rivières et mangroves. Leur carapace épineuse fait une armure.", "Rivers and mangroves. Their spiny shell makes armor."), icon=born('spiny_shell')),
    q('cb_chaos_carapace', 'cb_chaos_crabe', 'n', [it(born('spiny_shell_armor_helmet')), it(born('spiny_shell_armor_chestplate'))],
      ('Armure épineuse', 'Spiny Armor'),
      ("Treize carapaces. La première armure que le chaos te donne.", "Thirteen shells. Chaos gives you its first armor.")),
    q('cb_chaos_esprit', 'cb_chaos_bucheron', 'p', it(born('ethereal_spirit'), 4), ('Esprits éthérés', 'Ethereal Spirits'),
      ("Esprits tourmentés et vortex les laissent. Ils activent les amulettes et les lampes.",
       "Restless spirits and vortexes drop them. They power charms and lamps.")),
    q('cb_chaos_vortex', 'cb_chaos_esprit', 'n', it(born('dark_rod'), 2), ('Le vortex sombre', 'Dark Vortex'),
      ("Le vortex laisse des tiges sombres : le manche de toutes les armes de métal noir.",
       "Vortexes drop dark rods: the grip of every dark metal weapon.")),
    q('cb_chaos_metal', 'cb_chaos_porte', 'p', it(born('pieceofdarkmetal'), 18), ('Métal sombre brut', 'Dark Fragments'),
      ("Zombies à la porte, brutes et squelettes batteurs en laissent. Neuf fragments font un tas.",
       "Door zombies, brutes and thrashers drop them. Nine make a pile.")),
    q('cb_chaos_lingot', 'cb_chaos_metal', 'n', it(born('dark_metal_ingot'), 4), ('Lingots sombres', 'Dark Ingots'),
      ("Au haut fourneau : un tas donne un lingot, un fragment donne une pépite.",
       "In a blast furnace: a pile gives an ingot, a fragment a nugget.")),
    q('cb_chaos_manche', 'cb_chaos_lingot cb_chaos_vortex', 'g', it(born('bone_handle'), 2), ("Les manches d'os", 'Bone Handles'),
      ("Tige sombre, pépite et os. Avec eux s'ouvre l'arsenal maudit du chapitre suivant.",
       "Dark rod, nugget and bone. They open the cursed arsenal of the next chapter.")),
]

GRID_CHAOS = '''
.     pourri     porte    bucheron esprit vortex
.     .          .        metal    lingot .      manche
debut squelette  limier   alpha    piege
.     crabe      carapace
'''

# ---------------------------------------------------------------- 9. Born in Chaos : maîtres et arsenal
MAITRES = [
    q('cb_mait_debut', '', 'p', ('check',), ("L'arsenal maudit", 'Cursed Arsenal'),
      ("Des manches d'os et du métal sombre (chapitre précédent) pour les lames ; des maîtres du chaos pour les reliques.",
       "Bone handles and dark metal (previous chapter) make blades; masters of chaos yield relics."),
      icon=born('bone_handle')),
    q('cb_mait_epee', 'cb_mait_debut', 'n', it(born('sharpened_dark_metal_sword')), ('Lame aiguisée', 'Sharpened Blade'),
      ("Deux lingots sombres et un manche. Dégâts accrus contre les morts-vivants.",
       "Two dark ingots and a handle. Extra damage to the undead.")),
    q('cb_mait_hache', 'cb_mait_epee', 'g', it(born('great_reaper_axe')), ('Hache du faucheur', 'Reaper Axe'),
      ("Quatre lingots, deux manches : chaque mise à mort d'affilée te met en rage, jusqu'à cinq fois.",
       "Four ingots, two handles: each kill in a row fuels rampage, up to five times.")),
    q('cb_mait_marteau', 'cb_mait_epee', 'n', it(born('skullbreaker_hammer')), ('Marteau brise-crâne', 'Skullbreaker'),
      ("Bloc de métal sombre et deux manches : les coups sautés étourdissent.", "A dark metal block and two handles: jump attacks stun.")),
    q('cb_mait_araignee', 'cb_mait_debut', 'n', kill(born('mother_spider')), ('La mère araignée', 'Mother Spider'),
      ("90 points de vie, la nuit. Elle laisse des mandibules.", "90 health, at night. She drops mandibles."), icon=born('spider_mandible')),
    q('cb_mait_morsure', 'cb_mait_araignee', 'n', it(born('spider_bite_sword')), ('Épée morsure', 'Spider Bite'),
      ("Quatre mandibules, métal et manche : les ennemis infectés peuvent libérer des araignées apprivoisées.",
       "Four mandibles, metal and a handle: infected foes can release tamed spiders.")),
    q('cb_mait_cauchemar', 'cb_mait_debut', 'n', kill(born('nightmare_stalker')), ('Le Cauchemar', 'Nightmare Stalker'),
      ("Il apparaît après quelques jours. Il laisse griffes, peau et crâne.", "Appears after a few days. Drops claws, skin and skull."), icon=born('nightmare_claw')),
    q('cb_mait_faux', 'cb_mait_cauchemar', 'g', it(born('nightmare_scythe')), ('Faux du cauchemar', 'Nightmare Scythe'),
      ("Griffes, lingot et manches. Elle te soigne et flétrit la cible.", "Claws, ingot and handles. It heals you and withers the target.")),
    q('cb_mait_manteau', 'cb_mait_cauchemar', 'n', [it(born('nightmare_mantleofthe_night_helmet')), it(born('nightmare_mantleofthe_night_chestplate'))],
      ('Manteau de nuit', 'Night Mantle'),
      ("Peau de monstre, métal et crâne : tu files plus vite dans le noir.", "Monster skin, metal and a skull: you move faster in the dark.")),
    q('cb_mait_squelette', 'cb_mait_debut', 'n', kill(born('bonescaller')), ("L'appeleur d'os", 'Bonescaller'),
      ("Il lève des squelettes : tue-le d'abord.", "It raises skeletons: kill it first."), icon=born('orbofthe_summoner')),
    q('cb_mait_supreme', 'cb_mait_squelette', 'g', kill(born('supreme_bonescaller_stage_2')), ('Le suprême', 'The Supreme'),
      ("Très rare, en deux phases. Il peut laisser le totem de mort.", "Very rare, two phases. It can drop the death totem."), icon=born('death_totem')),
    q('cb_mait_chevalier', 'cb_mait_debut', 'n', it(born('dark_upgrade')), ('Amélioration noire', 'Dark Upgrade'),
      ("Les chevaliers du chaos déchus la laissent, rares comme eux. Elle se duplique avec des graines du chaos.",
       "Rare fallen chaos knights drop it. Duplicate it with seeds of chaos.")),
    q('cb_mait_armure', 'cb_mait_chevalier', 'f', [it(born('dark_metal_armor_chestplate')), it(born('dark_metal_armor_helmet'))],
      ('Armure noire', 'Dark Armor'),
      ("Netherite, plaque sombre (peau de monstre et lingots) et amélioration. En panoplie : rage en fin de vie et résistance au Wither.",
       "Netherite, a dark armor plate (monster skin and ingots) and the upgrade. Full set: rampage at low health and wither resistance.")),
    q('cb_mait_krampus', 'cb_mait_debut', 'g', kill(born('krampus')), ('Krampus', 'Krampus'),
      ("250 points de vie, dans les biomes froids après une dizaine de jours. Corne et éclats de gel.",
       "250 health, in cold biomes after about ten days. Horn and permafrost."), icon=born('krampus_horn')),
    q('cb_mait_givre', 'cb_mait_krampus', 'n', it(born('frostbitten_blade')), ('Lame du gel', 'Frostbitten Blade'),
      ("Éclats de permafrost, métal et manche : clic droit pour geler tout autour.", "Permafrost shards, metal and a handle: right-click freezes the area.")),
    q('cb_mait_voleur', 'cb_mait_krampus', 'n', kill(born('lifestealer_true_form')), ('Le Voleur de vie', 'Lifestealer'),
      ("Après une dizaine de jours. Abattu, il révèle sa vraie forme.", "After about ten days. Cut down, it shows its true form."), icon=born('lifestealer_skull')),
    q('cb_mait_mission', 'cb_mait_voleur', 'n', kill(born('missioner')), ('Le missionnaire', 'Missioner'),
      ("150 points de vie, après une dizaine de jours. Il laisse des amulettes de force, de vitesse ou d'invisibilité.",
       "150 health, after about ten days. Drops charms of power, speed or stealth."), icon=born('charmof_power')),
]

GRID_MAITRES = '''
.     epee       hache
.     .          marteau
.     araignee   morsure
.     cauchemar  faux
debut .          manteau
.     squelette  supreme
.     chevalier  armure
.
.     krampus    givre
.     .          voleur  mission
'''

# ---------------------------------------------------------------- 10. ArPhEx
ARPHEX = [
    q('cb_arp_debut', '', 'p', ('check',), ('La vermine géante', 'Giant Vermin'),
      ("ArPhEx lâche des arthropodes géants dans le monde et le Crawling, sa dimension. Chitine, crocs et glandes arment le chasseur.",
       "ArPhEx unleashes giant arthropods in the world and in the Crawling, its dimension. Chitin, fangs and glands arm the hunter."),
      icon=arp('chitin')),
    q('cb_arp_recluse', 'cb_arp_debut', 'p', kill(arp('spider_recluse'), 5), ('Les recluses', 'Recluse Spiders'),
      ("Fréquentes la nuit dans la plupart des biomes. Le fil vient avec elles.", "Common at night in most biomes. They give string."), icon=mc('string')),
    q('cb_arp_myriapode', 'cb_arp_debut', 'p', it(arp('chitin'), 8), ('La chitine', 'Chitin'),
      ("Les mille-pattes maraudeurs la lâchent ; quatre crocs nécrotiques en donnent aussi.",
       "Millipede marauders drop it; four necrotic fangs also make one.")),
    q('cb_arp_carapace', 'cb_arp_myriapode', 'n', [it(arp('chitin_armour_chestplate')), it(arp('chitin_armour_leggings'))],
      ('Armure de chitine', 'Chitin Armor'),
      ("Chitine et fil. Les jambières immunisent aux toiles ; la panoplie protège le dos.",
       "Chitin and string. Leggings resist webs; the full set protects your back.")),
    q('cb_arp_carapace2', 'cb_arp_carapace', 'n', it(arp('chitin_armour_tier_2_chestplate')), ('Chitine de rang 2', 'Tier 2 Chitin'),
      ("À la table de forgeron avec de la chitine.", "Smith it with chitin.")),
    q('cb_arp_carapace3', 'cb_arp_carapace2', 'g', it(arp('chitin_armour_tier_3_chestplate')), ('Chitine de rang 3', 'Tier 3 Chitin'),
      ("Avec un lingot de netherite : protège aussi tes compagnons apprivoisés.", "With netherite: also shields your tamed companions.")),
    q('cb_arp_croc', 'cb_arp_debut', 'p', it(arp('necrotic_fang'), 4), ('Crocs nécrotiques', 'Necrotic Fangs'),
      ("Scolopendres traqueuses et grands frelons les lâchent.", "Stalking centipedes and giant hornets drop them.")),
    q('cb_arp_scorpion', 'cb_arp_croc', 'p', it(arp('venomous_appendage')), ('Le dard', 'The Stinger'),
      ("Les scorpions frappeurs vivent dans les déserts et les badlands.", "Striker scorpions live in deserts and badlands.")),
    q('cb_arp_dague', 'cb_arp_scorpion', 'n', it(arp('dagger_of_dissolution')), ('Dague dissolvante', 'Dissolving Dagger'),
      ("Dard, croc et netherite : elle inflige la nécrose, qui amplifie tous les dégâts reçus.",
       "Stinger, fang and netherite: necrosis amplifies all damage taken.")),
    q('cb_arp_chair', 'cb_arp_debut', 'n', it(arp('mangled_spider_flesh'), 2), ('Chair de goliath', 'Goliath Flesh'),
      ("Les araignées goliaths des jungles et grottes luxuriantes. Elle sert à invoquer le Papillon-araignée.",
       "Goliath spiders of jungles and lush caves. Used to summon the Spider Moth.")),
    q('cb_arp_manteau', 'cb_arp_chair cb_arp_croc', 'n', it(arp('mantle_of_vitality')), ('Manteau de vitalité', 'Vitality Mantle'),
      ("Pommes dorées, crocs et chair mutilée : immunité au poison et au flétrissement.",
       "Golden apples, fangs and mangled flesh: immunity to poison and withering.")),
    q('cb_arp_fileuse', 'cb_arp_recluse', 'n', it(arp('silk_slinger')), ('Lance-soie', 'Silk Slinger'),
      ("Les araignées ravisseuses des forêts sombres laissent une filière géante. Un grappin !",
       "Snatcher spiders of dark forests drop giant spinnerets. A grappling hook!")),
    q('cb_arp_antenne', 'cb_arp_recluse', 'n', it(arp('crawling_compass')), ('Boussole rampante', 'Crawling Compass'),
      ("Antenne de papillon traqueur de lune, boussole et netherite. Elle trouve le château enfoui.",
       "A moontracker moth antenna, a compass and netherite. It finds the buried castle.")),
    q('cb_arp_chateau', 'cb_arp_antenne', 'g', ('dimension', arp('the_crawling')), ('Le Crawling', 'The Crawling'),
      ("Allume le portail du château avec un cristal abyssal. Les profondeurs y sont des couches, de plus en plus dangereuses.",
       "Light the castle portal with an abyssal crystal. Its layers grow deadlier the deeper you go."), icon=arp('crawling_compass')),
    q('cb_arp_cristal', 'cb_arp_chair', 'g', it(arp('abyssal_shard'), 4), ('Éclats abyssaux', 'Abyssal Shards'),
      ("Les araignées rôdeuses (mini-boss) en laissent ; quatre font un cristal. Le Papillon-araignée, invoqué avec du sable des âmes sur la chair puis le feu, en lâche un entier.",
       "Prowler minibosses drop them; four make a crystal. The Spider Moth (flesh block, soul sand on top, fire) drops a whole one.")),
    q('cb_arp_geode', 'cb_arp_cristal', 'n', it(arp('void_geode_shard'), 4), ('Éclats du vide', 'Void Shards'),
      ("Des araignées faucheuses dans les forêts. Quatre font une géode.", "From reaper spiders in forests. Four make a geode.")),
    q('cb_arp_lame', 'cb_arp_cristal cb_arp_manteau', 'g', it(arp('abyssal_blade')), ('Lame abyssale', 'Abyssal Blade'),
      ("Cristal, manteau, épée de netherite et Fléau des ténèbres (chair mutilée, diamant, cristal de l'End). Esquive et vol de vie.",
       "Crystal, mantle, netherite sword and Bane of Darkness. Dodge and lifesteal.")),
    q('cb_arp_tourment', 'cb_arp_lame cb_arp_geode', 'f', it(arp('core_of_eternal_suffering')), ('Le Tourmenteur', 'The Tormentor'),
      ("Le dieu final d'ArPhEx. Jette un cristal abyssal dans l'autel et prépare toute ton armure. Il laisse le Cœur de la souffrance.",
       "ArPhEx's final god. Throw an abyssal crystal into the altar and bring your best gear. It drops the Core of Suffering.")),
]

GRID_ARPHEX = '''
.     recluse    fileuse  .        .
.     .          antenne  chateau
.     myriapode  carapace carapace2 carapace3
debut croc       scorpion dague
.     chair      manteau  .        lame      tourment
.     .          cristal  geode
'''

# ---------------------------------------------------------------- 11. Mowzie's Mobs
MOWZIE = [
    q('cb_mow_debut', '', 'p', ('check',), ('Les vieux maîtres', 'Old Masters'),
      ("Mowzie's Mobs : peu de créatures, toutes mémorables. Leurs reliques ne se brisent jamais pour certaines.",
       "Mowzie's Mobs: few creatures, all memorable. Some of their relics never break."), icon=mow('wrought_helmet')),
    q('cb_mow_grottol', 'cb_mow_debut', 'p', kill(mow('grottol')), ('Le grottol', 'Grottol'),
      ("Une créature minérale profonde qui fuit vite. Elle contient un diamant.", "A deep mineral creature that flees fast. It holds a diamond."), icon=mc('diamond')),
    q('cb_mow_captif', 'cb_mow_grottol', 'p', it(mow('captured_grottol')), ('Grottol capturé', 'Captured Grottol'),
      ("Tue-le avec une pioche Toucher de soie pour l'emporter. Au four, il rend un diamant.",
       "Kill it with a Silk Touch pickaxe to carry it. Smelted it gives a diamond.")),
    q('cb_mow_naga', 'cb_mow_debut', 'n', kill(mow('naga'), 2), ('Les nagas', 'Nagas'),
      ("Serpents volants des côtes montagneuses, la nuit.", "Flying serpents of mountain coasts, at night."), icon=mow('naga_fang')),
    q('cb_mow_dague', 'cb_mow_naga', 'p', it(mow('naga_fang_dagger')), ('Dague de croc', 'Fang Dagger'),
      ("Croc, fer et bâton : empoisonne, dégâts doublés dans le dos. Le croc sert aussi aux fléchettes.",
       "Fang, iron and stick: poisons, double damage from behind. Fangs also make darts.")),
    q('cb_mow_sarbacane', 'cb_mow_naga', 'p', [it(mow('blowgun')), it(mow('dart'), 16)], ('La sarbacane', 'Blowgun'),
      ("Bambou et fil, puis des fléchettes à croc de naga : tir rapide, courte portée, empoisonnant.",
       "Bamboo and string, then naga fang darts: quick, short-range, poisonous.")),
    q('cb_mow_foliaath', 'cb_mow_debut', 'p', kill(mow('foliaath'), 5), ('Les foliaaths', 'Foliaaths'),
      ("Plantes carnivores des jungles, invisibles dans les feuilles.", "Carnivorous jungle plants, hidden among leaves."), icon=mow('foliaath_seed')),
    q('cb_mow_graine', 'cb_mow_foliaath', 'p', it(mow('foliaath_seed')), ('La graine gardienne', 'Guard Seed'),
      ("Plante-la dans l'herbe et jette-lui de la viande : en deux jours, un garde végétal.",
       "Plant it in grass and toss it meat: in two days, a plant guard.")),
    q('cb_mow_savane', 'cb_mow_debut', 'n', kill(mow('umvuthana_raptor'), 2), ('Les chefs masqués', 'Masked Raptors'),
      ("Les Umvuthana des savanes. Les raptors mènent la troupe.", "Umvuthana of the savannas. Raptors lead them."), icon=mow('umvuthana_mask_fury')),
    q('cb_mow_masque', 'cb_mow_savane', 'n', it(mow('umvuthana_mask_fury')), ('Masque de fureur', 'Mask of Fury'),
      ("Porté, il donne de la force. D'autres masques donnent vitesse, résistance ou santé.",
       "Worn, it grants strength. Other masks give speed, resistance or health.")),
    q('cb_mow_soleil', 'cb_mow_masque', 'g', it(mow('sol_visage')), ('Le Visage solaire', 'Sol Visage'),
      ("Umvuthi, l'oiseau solaire de son bosquet, le laisse. Indestructible, il appelle des alliés masqués. Contre sept blocs d'or, il offre plutôt sa bénédiction.",
       "Umvuthi, the sunbird of its grove, drops it. Unbreakable, it calls masked allies. For seven gold blocks it offers a blessing instead.")),
    q('cb_mow_chambre', 'cb_mow_debut', 'n', ('structure', mow('wrought_chamber')), ('La chambre de fer', 'Wrought Chamber'),
      ("Une salle souterraine où attend le colosse de fer forgé.", "An underground hall where the wrought colossus waits."), icon=mc('iron_block')),
    q('cb_mow_colosse', 'cb_mow_chambre', 'g', [kill(mow('ferrous_wroughtnaut')), it(mow('wrought_axe'))], ('Le Wroughtnaut', 'The Wroughtnaut'),
      ("Invulnérable de face : frappe son dos quand sa hache est coincée. Hache et casque incassables.",
       "Invulnerable from the front: strike its back while the axe is stuck. Unbreakable axe and helm."), icon=mow('wrought_axe')),
    q('cb_mow_gel', 'cb_mow_debut', 'n', ('structure', mow('frostmaw_spawn')), ('La tanière gelée', 'Frozen Lair'),
      ("Dans les plaines enneigées. Il dort : approche doucement.", "In snowy plains. It sleeps: come gently."), icon=mc('packed_ice')),
    q('cb_mow_frostmaw', 'cb_mow_gel', 'g', it(mow('ice_crystal')), ('Le cristal de glace', 'Ice Crystal'),
      ("Le Frostmaw (250 PV) le porte. On peut le voler pendant son sommeil, ou l'abattre. Il projette une tempête glacée.",
       "Frostmaw (250 HP) carries it. Steal it while it sleeps, or slay it. It channels an icy storm.")),
    q('cb_mow_monastere', 'cb_mow_debut', 'n', ('structure', mow('monastery')), ('Le monastère', 'The Monastery'),
      ("Tout en haut des pics : le Sculpteur y habite, gardé par des Bluffs.", "High on the peaks: the Sculptor lives there, guarded by Bluffs."), icon=mc('stone_bricks')),
    q('cb_mow_bluff', 'cb_mow_monastere', 'p', it(mow('bluff_rod')), ('Le bâton de Bluff', 'Bluff Rod'),
      ("Les Bluffs le laissent. Donne-le au Sculpteur pour commencer son épreuve.", "Bluffs drop it. Give it to the Sculptor to begin his test.")),
    q('cb_mow_gantelet', 'cb_mow_bluff', 'f', it(mow('earthrend_gauntlet')), ('Gantelet de terre', 'Earthrend Gauntlet'),
      ("Réussis l'épreuve du Sculpteur en temps limité. Lève des rochers, creuse des tunnels.",
       "Pass the Sculptor's timed test. Lift boulders, dig tunnels.")),
]

GRID_MOWZIE = '''
.     grottol   captif
.     naga      dague
.     .         sarbacane
debut foliaath  graine
.     savane    masque    soleil
.     chambre   colosse
.     gel       frostmaw
.     monastere bluff     gantelet
'''

# ---------------------------------------------------------------- 12. mutants et créatures de Monster Plus
MUTANTS = [
    q('cb_mut_debut', '', 'p', ('check',), ('Les aberrations', 'Aberrations'),
      ("Des mutants rares se glissent parmi les monstres ordinaires, et Monster Plus ajoute les siens. Le butin des mutants est unique.",
       "Rare mutants hide among ordinary monsters, and Monster Plus adds its own. Mutant loot is unique."), icon=mut('hulk_hammer')),
    q('cb_mut_zombie', 'cb_mut_debut', 'g', it(mut('hulk_hammer')), ('Le zombie mutant', 'Mutant Zombie'),
      ("Il se relève tant qu'on ne brûle pas son corps. Il laisse le marteau de Hulk, qui secoue le sol.",
       "It rises again unless you burn its body. Drops the Hulk Hammer, which shakes the ground.")),
    q('cb_mut_creeper', 'cb_mut_debut', 'n', it(mut('creeper_shard'), 1), ('Le creeper mutant', 'Mutant Creeper'),
      ("Gigantesques explosions. Son éclat est précieux.", "Enormous blasts. Its shard is precious.")),
    q('cb_mut_traqueur', 'cb_mut_creeper', 'p', it(mut('creeper_minion_tracker')), ('Le traqueur', 'Minion Tracker'),
      ("Fer et éclat de creeper : retrouve ton creeper apprivoisé.", "Iron and creeper shard: track your tamed creeper minion.")),
    q('cb_mut_enderman', 'cb_mut_debut', 'g', it(mut('endersoul_hand')), ("La main d'âme", 'Endersoul Hand'),
      ("De l'enderman mutant : elle te téléporte jusqu'à 128 blocs.", "From the mutant enderman: teleports you up to 128 blocks.")),
    q('cb_mut_squelette', 'cb_mut_debut', 'n', [it(mut('mutant_skeleton_rib'), 6), it(mut('mutant_skeleton_limb'), 2)],
      ('Les os géants', 'Giant Bones'),
      ("Le squelette mutant éclate en morceaux : côtes, membres, bassin, crâne.", "The mutant skeleton shatters into ribs, limbs, pelvis and skull.")),
    q('cb_mut_armure', 'cb_mut_squelette', 'n', it(mut('mutant_skeleton_boots')), ('Bottes mutantes', 'Mutant Boots'),
      ("Deux membres. La panoplie complète demande aussi côtes, épaulières et bassin.", "Two limbs. The full set also needs ribs, pads and pelvis.")),
    q('cb_mut_thorax', 'cb_mut_armure', 'n', it(mut('mutant_skeleton_chestplate')), ('Plastron mutant', 'Mutant Chestplate'),
      ("Bras (épaulières et membres) plus cage thoracique (six côtes).", "Arms (pads and limbs) plus rib cage (six ribs).")),
    q('cb_mut_eclat', 'cb_mut_debut', 'p', it('monsterplus:crystal_shard', 8), ('Fragments anciens', 'Ancient Fragments'),
      ("Les cristalliens de la nuit les laissent.", "Night-time crystalians drop them.")),
    q('cb_mut_cristal', 'cb_mut_eclat', 'n', it('monsterplus:ancient_crystal', 4), ('Cristal ancien', 'Ancient Crystal'),
      ("Quatre fragments, quatre améthystes, poudre de Blaze.", "Four fragments, four amethysts, blaze powder.")),
    q('cb_mut_lame', 'cb_mut_cristal', 'n', it('monsterplus:crystal_sword'), ('Épée de cristal', 'Crystal Sword'),
      ("Deux cristaux et un os.", "Two crystals and a bone.")),
    q('cb_mut_plastron', 'cb_mut_cristal', 'n', it('monsterplus:crystal_chestplate'), ('Plastron de cristal', 'Crystal Armor'),
      ("Huit cristaux. Une armure de collectionneur des profondeurs.", "Eight crystals. A collector's armor from the depths.")),
    q('cb_mut_ermite', 'cb_mut_debut', 'n', kill('monsterplus:abyssologer'), ("L'ermite des abysses", 'Abysswalker'),
      ("Il plonge le joueur dans les ténèbres. Rare.", "It plunges you into darkness. Rare."), icon=mc('crying_obsidian')),
    q('cb_mut_calmar', 'cb_mut_debut', 'n', kill('monsterplus:mother_lava_squid'), ('La mère des calmars', 'Lava Squid Mother'),
      ("Dans les lacs de lave du Nether, avec sa progéniture.", "In Nether lava lakes, with her brood."), icon=mc('magma_cream')),
]

GRID_MUTANTS = '''
.     zombie
.     creeper   traqueur
.     enderman
debut squelette armure   thorax
.     eclat     cristal  lame
.     .         .        plastron
.     ermite
.     calmar
'''

# ---------------------------------------------------------------- 13. grandes chasses (Monster Expansion)
CHASSES = [
    q('cb_chas_fonderie', '', 'n', it(mx('foundry')), ('La fonderie', 'The Foundry'),
      ("Planches, bûches et fer. Monster Expansion y façonne tout l'équipement tiré des cinq grands monstres.",
       "Planks, logs and iron. Monster Expansion crafts all hunting gear here.")),
    q('cb_chas_notes', 'cb_chas_fonderie', 'p', it(mx('guidebook')), ('Carnet de chasse', "Hunter's Notes"),
      ("Livre, épée, masse et lance de bois : le carnet décrit habitats, points faibles et missions.",
       "Book, sword, mace and spear: the notes list habitats, weak spots and assignments.")),
    q('cb_chas_lance', 'cb_chas_fonderie', 'p', [it(mx('iron_spear')), it(mx('iron_mace'))], ('Lance et masse', 'Spear and Mace'),
      ("La lance pour l'allonge, la masse pour les coups lourds.", "Spear for reach, mace for heavy blows.")),
    q('cb_chas_bouclier', 'cb_chas_lance', 'p', it(mx('taunt_shield')), ('Bouclier provocant', 'Taunt Shield'),
      ("Planche et fer : il attire l'attention du monstre, idéal en groupe.", "Plank and iron: draws the beast's attention, great in groups.")),
    q('cb_chas_ignathos', 'cb_chas_fonderie', 'g', kill(mx('ignathos')), ("L'Ignathos", 'Ignathos'),
      ("Forêts et collines venteuses : sa tanière est une structure. Feu et serres.",
       "Forests and windswept hills: its nest is a structure. Fire and talons."), icon=mx('ignathos_beak')),
    q('cb_chas_ignathos_a', 'cb_chas_ignathos', 'n', it(mx('ignathos_chestplate')), ("Plastron d'Ignathos", 'Ignathos Plate'),
      ("Peau, plumes et serres à la fonderie.", "Hide, feathers and talons at the foundry.")),
    q('cb_chas_faux', 'cb_chas_ignathos', 'n', it(mx('charcraw')), ('Le Charcraw', 'Charcraw'),
      ("Bec, cuir, os et poche ignée : l'arme de l'Ignathos.", "Beak, hide, bone and ignition crop: the Ignathos weapon.")),
    q('cb_chas_rhyza', 'cb_chas_leive', 'g', kill(mx('rhyza')), ('La Rhyza', 'Rhyza'),
      ("Dans les îles extérieures de l'End. Rapide, aveuglante.", "On the outer End islands. Fast and blinding."), icon=mx('rhyza_claw')),
    q('cb_chas_duskrend', 'cb_chas_rhyza', 'n', it(mx('duskrend')), ('Duskrend', 'Duskrend'),
      ("La lame de la Rhyza : griffes, carapace et noyau lumineux.", "The Rhyza blade: claws, carapace and gleam core.")),
    q('cb_chas_rakoth', 'cb_chas_ignathos', 'g', kill(mx('rakoth')), ('Le Rakoth', 'Rakoth'),
      ("Déserts et badlands, cuirassé comme un bastion.", "Deserts and badlands, armoured like a fortress."), icon=mx('rakoth_horn')),
    q('cb_chas_rempart', 'cb_chas_rakoth', 'g', it(mx('spire_shell_bulwark')), ('Rempart à pointes', 'Spire Bulwark'),
      ("Le plus lourd des boucliers, coiffé d'un noyau de bedrock.", "The heaviest shield, crowned with a bedrock core.")),
    q('cb_chas_leive', 'cb_chas_rakoth', 'g', kill(mx('leivekilth')), ('Le Leivekilth', 'Leivekilth'),
      ("1000 PV, sur l'océan gelé. Prépare un bateau et de quoi résister au froid.",
       "1000 HP, on frozen oceans. Bring a boat and cold protection."), icon=mx('leivekilth_tusk')),
    q('cb_chas_rime', 'cb_chas_leive', 'n', it(mx('rimescourge')), ('Fléau du givre', 'Rimescourge'),
      ("L'arme de glace : éclats de givre, glande et défenses.", "The ice weapon: hoarfrost shards, gland and tusks.")),
    q('cb_chas_skrythe', 'cb_chas_rhyza', 'g', kill(mx('skrythe')), ('Le Skrythe', 'Skrythe'),
      ("La grande wyverne des plaines, forêts et montagnes. Ses cris sonnent comme un orage.",
       "The great wyvern of plains, forests and mountains. Its cries rumble like storms."), icon=mx('skrythe_frill')),
    q('cb_chas_armure', 'cb_chas_skrythe', 'f', [it(mx('skrythe_chestplate')), it(mx('skrythe_helmet'))], ('Le trophée', 'The Trophy'),
      ("Écailles, membranes, collerette et netherite. La trophée des grands chasseurs.",
       "Plates, membranes, frill and netherite. The great hunter's trophy.")),
    q('cb_chas_cor', 'cb_chas_skrythe', 'n', it(mx('horn_of_the_shattercry')), ('Cor du cri brisé', 'Shattercry Horn'),
      ("Membrane, bâtons de Blaze, or et corde vocale du Skrythe.", "Membrane, blaze rods, gold and the Skrythe's vocal fold.")),
]

GRID_CHASSES = '''
.        lance    bouclier
.        notes
fonderie ignathos rakoth     leive    rhyza  skrythe   armure
.        .        ignathos_a rempart  rime   duskrend  cor
.        .        faux
'''

# ---------------------------------------------------------------- 14. bestiaire des terres
TERRES = [
    q('cb_terre_dico', '', 'n', it(ale('animal_dictionary')), ('Le dictionnaire', 'Animal Dictionary'),
      ("Alex's Mobs : livre et colorant vert avec un butin d'animal. Chaque page raconte habitat, dressage et usages.",
       "Alex's Mobs: book and green dye with an animal drop. Each page tells habitat, taming and uses.")),
    q('cb_terre_ours', 'cb_terre_dico', 'p', it(ale('bear_fur'), 5), ('Le grizzly', 'Grizzly Bear'),
      ("Dans les forêts. Garde tes distances : neutre de loin, féroce de près.", "In forests. Keep away: calm from afar, fierce up close.")),
    q('cb_terre_raton', 'cb_terre_ours', 'p', it(ale('raccoon_tail')), ('Le raton laveur', 'Raccoon'),
      ("Forêts et plaines, voleur de coffres. Sa queue tombe parfois.", "Forests and plains, a chest thief. Sometimes drops its tail.")),
    q('cb_terre_trappeur', 'cb_terre_raton', 'n', it(ale('frontier_cap')), ('La toque du trappeur', 'Frontier Cap'),
      ("Fourrure d'ours, queue de raton et casque de cuir : plus rapide accroupi.", "Bear fur, raccoon tail and leather cap: faster while sneaking.")),
    q('cb_terre_croco', 'cb_terre_dico', 'p', it(ale('crocodile_scute'), 8), ('Le crocodile', 'Crocodile'),
      ("Rivières et marais. Bloque son bond pour l'étourdir.", "Rivers and swamps. Block its lunge to stun it.")),
    q('cb_terre_plastron', 'cb_terre_croco', 'n', it(ale('crocodile_chestplate')), ('Plastron de croco', 'Croc Chestplate'),
      ("Huit écailles : tu nages plus vite.", "Eight scutes: swim faster.")),
    q('cb_terre_serpent', 'cb_terre_dico', 'p', it(ale('rattlesnake_rattle')), ('Le serpent à sonnette', 'Rattlesnake'),
      ("Déserts et badlands. Le grelot prévient avant la morsure.", "Deserts and badlands. The rattle warns before the bite.")),
    q('cb_terre_maraca', 'cb_terre_serpent', 'p', it(ale('maraca')), ('La maraca', 'Maraca'),
      ("Grelot, planches et bâton : les cafards du coin adorent.", "Rattle, planks and a stick: local cockroaches love it.")),
    q('cb_terre_coureur', 'cb_terre_serpent', 'n', it(ale('roadrunner_boots')), ('Bottes de géocoucou', 'Roadrunner Boots'),
      ("Plumes de géocoucou, bottes de cuir et grès ciselé : course sur le sable.", "Roadrunner feathers, leather boots and chiseled sandstone: fast on sand.")),
    q('cb_terre_kangourou', 'cb_terre_dico', 'p', it(ale('kangaroo_hide'), 3), ('Le kangourou', 'Kangaroo'),
      ("Savanes et badlands. Il boxe : ne le provoque pas pour rien.", "Savannas and badlands. It boxes: do not provoke it idly.")),
    q('cb_terre_emeu', 'cb_terre_kangourou', 'n', it(ale('emu_leggings')), ("Jambières d'émeu", 'Emu Leggings'),
      ("Plumes d'émeu et cuir de kangourou : de quoi esquiver les projectiles.", "Emu feathers and kangaroo hide: for dodging projectiles.")),
    q('cb_terre_orignal', 'cb_terre_dico', 'n', it(ale('moose_headgear')), ('Les bois d\'élan', 'Moose Headgear'),
      ("L'élan des toundras perd un de ses bois de temps à autre. Deux bois, fer et fil.", "Tundra moose shed antlers now and then. Two antlers, iron and string.")),
    q('cb_terre_aigle', 'cb_terre_dico', 'n', adv('alexsmobs:alexsmobs/tame_bald_eagle'), ('Fauconnerie', 'Falconry'),
      ("Apprivoise un pygargue à l'huile de poisson ; le gant de fauconnerie le lance sur tes proies.",
       "Tame a bald eagle with fish oil; the falconry glove sends it after prey."), icon=ale('falconry_glove')),
    q('cb_terre_gorille', 'cb_terre_dico', 'n', adv('alexsmobs:alexsmobs/tame_gorilla'), ('Ami des gorilles', 'Gorilla Friend'),
      ("Donne des bananes (feuilles de jungle) à un gorille.", "Feed a gorilla bananas from jungle leaves."), icon=ale('banana')),
    q('cb_terre_elephant', 'cb_terre_dico', 'n', adv('alexsmobs:alexsmobs/tame_elephant'), ("Monture d'éléphant", 'Elephant Mount'),
      ("La fleur d'acacia apprivoise un éléphant non défensif des savanes. Selle, coffre et tapis.",
       "Acacia blossoms tame a non-tusked savanna elephant. Saddle, chest and carpet."), icon=ale('acacia_blossom')),
    q('cb_terre_tigre', 'cb_terre_gorille', 'g', adv('alexsmobs:alexsmobs/tigers_blessing'), ('Bénédiction du tigre', "Tiger's Blessing"),
      ("Nourris un tigre de jungle de bambou avec poulet ou porc : il te laisse approcher et te défend.",
       "Feed a bamboo jungle tiger chicken or pork: it lets you near and defends you."), icon=mc('porkchop')),
]

GRID_TERRES = '''
.    ours      raton    trappeur
.    croco     plastron
.    serpent   maraca
.    .         coureur
dico kangourou emeu
.    orignal
.    aigle
.    gorille   tigre
.    elephant
'''

# ---------------------------------------------------------------- 15. bestiaire des mers et des mondes
MERS = [
    q('cb_mer_debut', '', 'p', ('check',), ("Mers et au-delà", 'Seas and Beyond'),
      ("Les eaux, le Nether et l'End abritent des bêtes qui rendent d'étranges services à qui les chasse.",
       "Seas, Nether and End hide beasts that reward the daring."), icon=ale('shark_tooth')),
    q('cb_mer_requin', 'cb_mer_debut', 'p', it(ale('shark_tooth'), 4), ('Dents de requin', 'Shark Teeth'),
      ("Les requins-marteaux des eaux chaudes en perdent parfois.", "Warm-water hammerheads sometimes lose them.")),
    q('cb_mer_fleche', 'cb_mer_requin', 'p', it(ale('shark_tooth_arrow'), 16), ('Flèches à requin', 'Shark Arrows'),
      ("Dent, bâton et algue : idéales sous l'eau.", "Tooth, stick and kelp: ideal underwater.")),
    q('cb_mer_grappin', 'cb_mer_debut', 'n', it(ale('squid_grapple')), ('Grappin tentacule', 'Squid Grapple'),
      ("Trois tentacules perdus (les cachalots chassent les calmars géants), arbalète et cuivre.",
       "Three lost tentacles, a crossbow and copper.")),
    q('cb_mer_echo', 'cb_mer_debut', 'n', it(ale('echolocator')), ("L'écholocateur", 'Echolocator'),
      ("Ambre gris et dents de cachalot, plus du fer : il sonde les cavernes.",
       "Ambergris, cachalot teeth and iron: it probes caves.")),
    q('cb_mer_bouclier', 'cb_mer_requin cb_mer_grappin', 'g', it(ale('shield_of_the_deep')), ('Bouclier des abysses', 'Shield of the Deep'),
      ("Dents dentelées de requin-lézard, prismarine et cœur de la mer.", "Frilled shark serrated teeth, prismarine and a heart of the sea.")),
    q('cb_mer_mosquito', 'cb_mer_debut', 'p', it(ale('mosquito_proboscis'), 2), ('Moustique écarlate', 'Crimson Mosquito'),
      ("Forêts carmin : il s'accroche et boit ton sang.", "Crimson forests: it latches on and drinks your blood.")),
    q('cb_mer_straddle', 'cb_mer_mosquito', 'n', it(ale('straddlite'), 4), ('La straddlite', 'Straddlite'),
      ("Des straddlers des deltas de basalte, agressifs et résistants.", "From aggressive straddlers of the basalt deltas.")),
    q('cb_mer_planche', 'cb_mer_straddle', 'g', it(ale('straddleboard')), ('Surf de lave', 'Lava Board'),
      ("Straddlite et netherite : surfe sur la lave.", "Straddlite and netherite: surf on lava.")),
    q('cb_mer_guster', 'cb_mer_debut', 'p', it(ale('guster_eye')), ('Les gusters', 'Gusters'),
      ("Esprits de sable qui n'apparaissent que par temps d'orage dans les déserts.", "Sand spirits that only manifest during desert storms.")),
    q('cb_mer_sable', 'cb_mer_guster', 'p', it(ale('pocket_sand')), ('Sable de poche', 'Pocket Sand'),
      ("Œil de guster, cuir et sable : de quoi aveugler en fuyant.", "Guster eye, leather and sand: blind them as you flee.")),
    q('cb_mer_froid', 'cb_mer_debut', 'n', it(ale('froststalker_helmet')), ('Casque de givre', 'Froststalker Helm'),
      ("La meute des pics glacés laisse des cornes. Une corne et de la glace compacte.", "Ice peak stalker packs drop horns. One horn and packed ice.")),
    q('cb_mer_sunbird', 'cb_mer_debut', 'n', adv('alexsmobs:alexsmobs/sunbird_blessing'), ("L'oiseau de soleil", 'Sunbird'),
      ("Tout en haut des montagnes. Approche-le sans jamais le frapper : sa bénédiction facilite le vol.",
       "High on the peaks. Approach without hitting: its blessing eases flight."), icon=mc('glowstone_dust')),
    q('cb_mer_ver_appat', 'cb_mer_mosquito', 'n', it(ale('mysterious_worm')), ('Le ver mystérieux', 'Mysterious Worm'),
      ("Une larve de moustique dans la capside d'un enderiophage (End) donne l'appât.",
       "A mosquito larva inside an enderiophage's capsid becomes the bait.")),
    q('cb_mer_ver', 'cb_mer_ver_appat', 'f', adv('alexsmobs:alexsmobs/void_worm_kill'), ('Le ver du vide', 'Void Worm'),
      ("Jette l'appât dans le vide de l'End. Le boss d'Alex's Mobs se scinde en plusieurs morceaux.",
       "Toss the bait into the End void. Alex's Mobs boss splits into pieces."), icon=ale('void_worm_eye')),
    q('cb_mer_faille', 'cb_mer_ver', 'g', it(ale('dimensional_carver')), ('Le tailleur de failles', 'Dimensional Carver'),
      ("Mandibules, œil du ver et netherite : un portail de poche.", "Worm mandibles, eye and netherite: a pocket portal.")),
]

GRID_MERS = '''
.     requin    fleche
.     .         bouclier
.     grappin
.     echo
debut mosquito  straddle  planche
.     .         ver_appat ver     faille
.     guster    sable
.     froid
.     sunbird
'''

COMBAT = 'combat'
CHAPTERS = [
    chapter('combat_armes', 1, mc('iron_sword'), ('Les premières armes', 'First Weapons'),
            ("Épée, arc, bouclier : de quoi survivre et chasser.", 'Sword, bow, shield: survive and hunt.'),
            ARMES, GRID_ARMES, 'cb_armes_', group=COMBAT),
    chapter('combat_nuit', 2, mc('bone'), ('La nuit', 'The Night'),
            ('Les monstres ordinaires et ce qu’ils rapportent.', 'Ordinary monsters and what they yield.'),
            NUIT, GRID_NUIT, 'cb_nuit_', group=COMBAT),
    chapter('combat_forge', 3, mega('forge_block'), ('La forge d’armes', 'The Weapon Forge'),
            ('Des marteaux aux lames historiques.', 'From hammers to historical blades.'),
            FORGE, GRID_FORGE, 'cb_forge_', group=COMBAT),
    chapter('combat_armures', 4, mc('netherite_chestplate'), ('Les armures', 'Armors'),
            ('Diamant, netherite et tenues militaires.', 'Diamond, netherite and military gear.'),
            ARMURES, GRID_ARMURES, 'cb_armure_', group=COMBAT),
    chapter('combat_epreuves', 5, mc('nether_star'), ('Les grandes épreuves', 'Great Trials'),
            ('Wither, Warden et dragon.', 'Wither, Warden and dragon.'),
            EPREUVES, GRID_EPREUVES, 'cb_boss_', group=COMBAT),
    chapter('combat_illageois', 6, mc('crossbow'), ('Les illageois', 'The Illagers'),
            ('Raids, tours et invocateur.', 'Raids, towers and the invoker.'),
            ILLAGEOIS, GRID_ILLAGEOIS, 'cb_ill_', group=COMBAT),
    chapter('combat_zombies', 7, mc('rotten_flesh'), ('Les contaminés', 'The Infected'),
            ('Variantes de biome et zombies en tenue.', 'Biome variants and uniformed zombies.'),
            ZOMBIES, GRID_ZOMBIES, 'cb_zomb_', group=COMBAT),
    chapter('combat_chaos', 8, born('pieceofdarkmetal'), ('Nés du chaos', 'Born in Chaos'),
            ('La horde maudite et le métal sombre.', 'The cursed horde and dark metal.'),
            CHAOS, GRID_CHAOS, 'cb_chaos_', group=COMBAT),
    chapter('combat_maitres', 9, born('nightmare_scythe'), ('Les maîtres du chaos', 'Masters of Chaos'),
            ('Boss, reliques et armes maudites.', 'Bosses, relics and cursed weapons.'),
            MAITRES, GRID_MAITRES, 'cb_mait_', group=COMBAT),
    chapter('combat_arphex', 10, arp('chitin'), ('La vermine géante', 'Giant Vermin'),
            ('Arthropodes, chitine et le Tourmenteur.', 'Arthropods, chitin and the Tormentor.'),
            ARPHEX, GRID_ARPHEX, 'cb_arp_', group=COMBAT),
    chapter('combat_mowzie', 11, mow('wrought_helmet'), ('Anciens seigneurs', 'Ancient Lords'),
            ("Les boss de Mowzie's Mobs.", "Mowzie's Mobs bosses."),
            MOWZIE, GRID_MOWZIE, 'cb_mow_', group=COMBAT),
    chapter('combat_aberrations', 12, mut('hulk_hammer'), ('Mutants et cristaux', 'Mutants and Crystals'),
            ('Butins uniques des créatures mutées.', 'Unique loot from mutated creatures.'),
            MUTANTS, GRID_MUTANTS, 'cb_mut_', group=COMBAT),
    chapter('combat_grandes_chasses', 13, mx('guidebook'), ('Les grandes chasses', 'The Great Hunts'),
            ('Cinq monstres colossaux et leur équipement.', 'Five colossal beasts and their gear.'),
            CHASSES, GRID_CHASSES, 'cb_chas_', group=COMBAT),
    chapter('combat_bestiaire_terres', 14, ale('animal_dictionary'), ('Bestiaire des terres', 'Land Bestiary'),
            ('Chasser et apprivoiser les bêtes des biomes.', 'Hunt and tame the beasts of each biome.'),
            TERRES, GRID_TERRES, 'cb_terre_', group=COMBAT),
    chapter('combat_bestiaire_mers', 15, ale('shark_tooth'), ('Mers et autres mondes', 'Seas and Worlds'),
            ('Des fonds marins au ver du vide.', 'From the sea floor to the Void Worm.'),
            MERS, GRID_MERS, 'cb_mer_', group=COMBAT),
]
