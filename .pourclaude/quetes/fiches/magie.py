from fiche import chapter, quest as q

COULEURS = ('white orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red '
            'black').split()

SOURCES = (
    # roche vivante : purifiée par la pâquerette pure (recette botania:pure_daisy, sortie en bloc)
    # fleurs mystiques : générées dans le monde
    [f'botania:{c}_mystical_flower' for c in COULEURS]
    + [
        # recettes au format « botania:gog_alternation », que le contrôle ne lit pas
        'botania:mana_spreader', 'botania:orechid', 'botania:fertilizer', 'botania:livingrock',
        # la recette utilise le tag « planks » sans espace de noms, que le contrôle ne résout pas
        'apotheosis:gem_cutting_table',
        # butin du Gardien de Gaïa ; air de l'End capturé à la bouteille
        'botania:life_essence', 'botania:ender_air_bottle',
        # fleur cristalline : générée dans le monde (les cristaux magiques en viennent)
        'ebwizardry:crystal_flower',
        # butin des rémanents, des coffres et des sanctuaires ; autel des ruines de bibliothèque
        'ebwizardry:spectral_dust_fire', 'ebwizardry:magic_crystal_grand', 'ebwizardry:identification_scroll',
        'ebwizardry:imbuement_altar', 'ebwizardry:ruined_spell_book',
        # recettes ajoutées par le code d'Apotheosis (EnchModule), absentes des JSON
        'apotheosis:hellshelf', 'apotheosis:seashelf', 'apotheosis:scrap_tome', 'apotheosis:beeshelf',
        # gemmes : butin ; poussière : enclume tombant sur une gemme ; matériaux : table de recyclage
        'apotheosis:gem', 'apotheosis:gem_dust', 'apotheosis:common_material', 'apotheosis:mythic_material',
        'apotheosis:epic_material',
        # recettes de brassage et de charmes propres à Apotheosis ; patte lâchée par les lapins
        'apotheosis:potion_charm', 'apotheosis:lucky_foot',
        # artefacts : coffres, campements, mimics et créatures équipées
        'artifacts:everlasting_beef', 'artifacts:umbrella', 'artifacts:cloud_in_a_bottle',
        'artifacts:bunny_hoppers', 'artifacts:running_shoes', 'artifacts:snorkel', 'artifacts:night_vision_goggles',
        'artifacts:crystal_heart', 'artifacts:power_glove', 'artifacts:lucky_scarf', 'artifacts:pickaxe_heater',
        'artifacts:digging_claws', 'artifacts:helium_flamingo',
    ]
)


def it(name, n=1, mod='botania'):
    return ('item', name if ':' in name else f'{mod}:{name}', n)


def wz(name, n=1):
    return it(name, n, 'ebwizardry')


def ap(name, n=1):
    return it(name, n, 'apotheosis')


def mc(name, n=1):
    return it(name, n, 'minecraft')


def af(name, n=1):
    return it(name, n, 'artifacts')


def adv(path):
    return ('advancement', path)


# ---------------------------------------------------------------- Botania : les fleurs
FLEURS = [
    q('mag_lexique', '', 'p', it('lexicon'), ('La Lexica Botania', 'Lexica Botania'),
      ("Un **livre** et une **pousse d'arbre** donnent le grimoire des botanistes. Lis ses entrées en italique : la Sève des Skyzer y parle, et elle y explique tout.",
       "A **book** and a **sapling** make the botanist's grimoire. Read the entries in italics first: the Skyzer Sap speaks there and explains everything.")),
    q('mag_fleurs', 'mag_lexique', 'p', adv('botania:main/flower_pickup'), ('Les fleurs mystiques', 'Mystical Flowers'),
      ("Des fleurs qui scintillent poussent un peu partout, en **seize couleurs**. Cueilles-en : elles sont la matière première de toute la botanique magique.",
       "Sparkling flowers grow all around, in **sixteen colours**. Pick some: they are the raw material of all magical botany."),
      icon='botania:white_mystical_flower'),
    q('mag_petales', 'mag_fleurs', 'p', it('white_petal', 8), ('Les pétales', 'Petals'),
      ("Une fleur dans la grille d'artisanat donne deux **pétales**, une grande fleur en donne quatre. Commence par le blanc : la première plante magique en réclame.",
       "A flower in the crafting grid gives two **petals**, a tall one gives four. Start with white: the first magical plant needs them.")),
    q('mag_sac', 'mag_fleurs', 'p', it('flower_bag'), ('Le sac à fleurs', 'Flower Pouch'),
      ("De la laine et des pétales. Il range une pile de chaque couleur et ramasse tout seul les fleurs, tant que tu ne le tiens pas dans ta main principale.",
       "Wool and petals. It holds a stack of every colour and picks flowers up by itself, as long as it is not in your main hand.")),
    q('mag_apothicaire', 'mag_petales', 'n', it('apothecary_default'), ("L'apothicaire", 'Petal Apothecary'),
      ("De la pierre taillée et un pétale. Remplis-le d'**eau**, jette les pétales d'une recette, puis une **graine** : la fleur naît. Toutes les plantes de Botania viennent de là.",
       "Cobblestone and a petal. Fill it with **water**, throw in a recipe's petals, then **seeds**: the flower is born. Every Botania plant comes from here.")),
    q('mag_paquerette', 'mag_apothicaire', 'g', it('pure_daisy'), ('Pâquerette pure', 'Pure Daisy'),
      ("Quatre pétales **blancs**. Plantée, elle purifie les bûches et la pierre posées tout autour d'elle : après une petite minute, elles deviennent vivantes.",
       "Four **white** petals. Once planted, it purifies the logs and stone placed around it: after a minute or so, they come alive.")),
    q('mag_boisvivant', 'mag_paquerette', 'p', it('livingwood_log', 16), ('Le vifbois', 'Livingwood'),
      ("Entoure la pâquerette de huit bûches et attends. Le **vifbois** sert aux brindilles, aux diffuseurs de mana et à la plupart des outils.",
       "Surround the daisy with eight logs and wait. **Livingwood** makes twigs, mana spreaders and most tools.")),
    q('mag_roche', 'mag_paquerette', 'n', it('livingrock', 16), ('La viveroche', 'Livingrock'),
      ("Même principe avec de la **pierre** lisse. La viveroche fait les bassins de mana, l'autel runique et les tablettes.",
       "Same idea with **stone**. Livingrock makes mana pools, the runic altar and tablets.")),
    q('mag_brindille', 'mag_boisvivant', 'p', it('livingwood_twig', 4), ('Les brindilles', 'Livingwood Twigs'),
      ("Deux bûches de vifbois en diagonale. Le manche de la baguette, des épées et des bâtons.",
       "Two livingwood logs placed diagonally. The handle of wands, swords and rods.")),
    q('mag_baguette', 'mag_brindille', 'n', it('twig_wand'), ('La baguette sylvestre', 'Wand of the Forest'),
      ("Des brindilles et deux pétales. En mode **liaison**, accroupi + clic sur un bloc puis sur sa cible les relie. Accroupi + clic dans le vide change de mode.",
       "Twigs and two petals. In **bind** mode, sneak-click a block then its target to link them. Sneak-click in the air to switch modes.")),
    q('mag_caisse', 'mag_boisvivant', 'p', it('open_crate'), ('La caisse percée', 'Open Crate'),
      ("En vifbois : les objets qu'on y fait entrer tombent par dessous. Avec un entonnoir, elle nourrit tes fleurs toute seule.",
       "Made of livingwood: items sent inside drop out below. With a hopper, it feeds your flowers on its own.")),
    q('mag_engrais', 'mag_petales', 'p', it('fertilizer', 4), ("L'engrais floral", 'Floral Fertilizer'),
      ("Poudre d'os et quatre teintures. Utilisé sur de l'herbe, il fait pousser des fleurs mystiques : plus besoin de courir le monde.",
       "Bone meal and four dyes. Used on grass, it grows mystical flowers: no more roaming the world.")),
]
GRID_FLEURS = '''
. . . . . . caisse
. . . . . boisvivant brindille baguette
. . . . paquerette roche
. . petales apothicaire
lexique fleurs . engrais
. . sac
'''

# ---------------------------------------------------------------- Botania : le mana
MANA = [
    q('mag_mana', 'mag_roche mag_boisvivant', 'p', ('check',), ('Le mana', 'Mana'),
      ("La Sève coule sous deux formes : des fleurs la **produisent**, des bassins la **gardent**. Entre les deux, un diffuseur la lance. Monte ton premier circuit.",
       "The Sap flows in two shapes: flowers **produce** it, pools **store** it. Between them, a spreader throws it. Build your first circuit."),
      icon='botania:mana_spreader'),
    q('mag_diffuseur', 'mag_mana', 'n', it('mana_spreader'), ('Le diffuseur', 'Mana Spreader'),
      ("Du vifbois, un lingot de **cuivre** et un pétale. Les fleurs proches s'y lient d'elles-mêmes ; vise le bassin avec la baguette (accroupi + clic sur le diffuseur puis la cible).",
       "Livingwood, a **copper** ingot and a petal. Nearby flowers bind to it on their own; aim it at the pool with your wand (sneak-click spreader, then target).")),
    q('mag_bassin', 'mag_mana', 'g', it('mana_pool'), ('Le bassin de mana', 'Mana Pool'),
      ("En viveroche. Il stocke le mana, alimente les fleurs actives et **infuse** les objets jetés dedans : la porte de tous les matériaux magiques.",
       "Made of livingrock. It stores mana, powers functional flowers and **infuses** items thrown into it: the door to every magical material.")),
    q('mag_endoflamme', 'mag_diffuseur', 'n', it('endoflame', 2), ("L'endoflamme", 'Endoflame'),
      ("Pétales marron, rouge et gris clair. Elle brûle les combustibles jetés près d'elle : charbon, charbon de bois, planches. Ta première source de mana automatisable.",
       "Brown, red and light gray petals. It burns fuel dropped nearby: coal, charcoal, planks. Your first mana source that can be automated.")),
    q('mag_hydrangea', 'mag_diffuseur', 'p', it('hydroangeas', 2), ('L’hydroangelle', 'Hydroangeas'),
      ("Pétales bleus et cyan. Elle boit l'eau **dormante** autour d'elle et produit doucement, sans surveillance, mais elle se fane au bout de quelques jours.",
       "Blue and cyan petals. It drinks **still** water around it and produces slowly without care, but decays after a few days.")),
    q('mag_manaacier', 'mag_bassin', 'g', it('manasteel_ingot', 16), ('Le manacier', 'Manasteel'),
      ("Jette un lingot de **fer** dans le bassin : il en ressort chargé. Le métal de base de Botania, des outils jusqu'aux runes.",
       "Throw an **iron** ingot into the pool: it comes out charged. Botania's base metal, from tools to runes.")),
    q('mag_perle', 'mag_bassin', 'p', it('mana_pearl', 4), ('Perles de mana', 'Mana Pearls'),
      ("Une **perle de l'Ender** infusée. Il en faut pour la tablette, le catalyseur et le terracier.",
       "An infused **ender pearl**. Needed for the tablet, the catalyst and Terrasteel.")),
    q('mag_diamant', 'mag_bassin', 'n', it('mana_diamond', 4), ('Diamants de mana', 'Mana Diamonds'),
      ("Un **diamant** dans le bassin. Il coûte bien plus de mana que le fer : garde tes fleurs nourries.",
       "A **diamond** in the pool. It costs far more mana than iron: keep your flowers fed.")),
    q('mag_poudre', 'mag_bassin', 'p', it('mana_powder', 16), ('La poudre de mana', 'Mana Powder'),
      ("Infuse poudre à canon, redstone, glowstone, sucre ou teinture. Elle entre dans les runes élémentaires.",
       "Infuse gunpowder, redstone, glowstone, sugar or dye. It goes into the elemental runes.")),
    q('mag_ficelle', 'mag_bassin', 'p', it('mana_string', 12), ('La ficelle de mana', 'Mana String'),
      ("De la **ficelle** infusée : pendentifs, arcs et tissu magique.",
       "Infused **string**: pendants, bows and magic cloth.")),
    q('mag_outils_mana', 'mag_manaacier', 'p', it('manasteel_pick'), ('Outils en manacier', 'Manasteel Tools'),
      ("Lingots et brindilles. Quand ils s'usent, ils se réparent avec le mana que tu portes sur toi.",
       "Ingots and twigs. As they wear, they repair themselves with the mana you carry.")),
    q('mag_armure_mana', 'mag_manaacier', 'p', [it('manasteel_helmet'), it('manasteel_chestplate'), it('manasteel_leggings'), it('manasteel_boots')],
      ('Armure en manacier', 'Manasteel Armor'),
      ("Les quatre pièces en manacier. Elles se réparent au mana, et deviendront plus tard la base de l'armure en terracier.",
       "All four manasteel pieces. They repair with mana and later become the base of Terrasteel armor.")),
    q('mag_lentille', 'mag_manaacier', 'p', it('lens_normal'), ('Les lentilles', 'Mana Lenses'),
      ("Manacier et verre. Montée sur un diffuseur, une lentille change la salve ; les suivantes la rendent rapide, explosive, collante...",
       "Manasteel and glass. On a spreader, a lens changes the burst; later ones make it fast, explosive, sticky and more.")),
    q('mag_tablette', 'mag_perle', 'n', it('mana_tablet'), ('La tablette de mana', 'Mana Tablet'),
      ("De la viveroche autour d'une perle ou d'un diamant de mana. Jette-la dans un bassin pour la remplir : tes outils y puisent dans ton inventaire.",
       "Livingrock around a mana pearl or diamond. Toss it into a pool to fill it: your tools draw from it in your inventory.")),
    q('mag_bague_mana', 'mag_tablette', 'p', it('mana_ring'), ('La bague de mana', 'Band of Mana'),
      ("Manacier et tablette : une réserve portée au doigt, qui libère une case d'inventaire.",
       "Manasteel and a tablet: a mana reserve worn on your finger, freeing an inventory slot.")),
    q('mag_tissu', 'mag_ficelle', 'p', it('manaweave_cloth', 8), ('La manasoie', 'Manaweave Cloth'),
      ("La ficelle de mana tissée. La tenue complète renforce les effets de tes bâtons de Botania.",
       "Woven mana string. The full outfit powers up your rods.")),
    q('mag_alchimie', 'mag_perle', 'p', it('alchemy_catalyst'), ("L'alchimie de mana", 'Mana Alchemy'),
      ("Alambic, or, perle de mana et viveroche, posé **sous** un bassin : il transmute (verrues du Nether, cuir, perles...). La Lexica liste chaque échange.",
       "Brewing stand, gold, mana pearl and livingrock, placed **under** a pool: it transmutes (nether wart, leather, pearls...). The Lexica lists every trade.")),
]
GRID_MANA = '''
. . endoflamme
. diffuseur hydrangea
.
. . manaacier outils_mana
. . . armure_mana
mana . . lentille
. bassin perle tablette bague_mana
. . diamant alchimie
. . poudre
. . ficelle tissu
'''

# ---------------------------------------------------------------- Botania : les runes
RUNES = [
    q('mag_autel', 'mag_perle', 'g', it('runic_altar'), ("L'autel runique", 'Runic Altar'),
      ("Viveroche et perle (ou diamant) de mana. Pose les ingrédients dessus, vise-le avec un diffuseur, puis ajoute une **viveroche** et clique à la baguette.",
       "Livingrock and a mana pearl (or diamond). Put ingredients on it, aim a spreader at it, then add **livingrock** and click with your wand.")),
    q('mag_rune_eau', 'mag_autel', 'p', it('rune_water'), ("Rune de l'eau", 'Rune of Water'),
      ("Poudre de mana, manacier, poudre d'os, canne à sucre et canne à pêche.",
       "Mana powder, manasteel, bone meal, sugar cane and a fishing rod.")),
    q('mag_rune_feu', 'mag_autel', 'p', it('rune_fire'), ('Rune du feu', 'Rune of Fire'),
      ("Poudre de mana, manacier, brique du Nether, poudre à canon et verrue du Nether.",
       "Mana powder, manasteel, nether brick, gunpowder and nether wart.")),
    q('mag_rune_terre', 'mag_autel', 'p', it('rune_earth'), ('Rune de la terre', 'Rune of Earth'),
      ("Poudre de mana, manacier, pierre, bloc de charbon et un champignon.",
       "Mana powder, manasteel, stone, a block of coal and a mushroom.")),
    q('mag_rune_air', 'mag_autel', 'p', it('rune_air'), ("Rune de l'air", 'Rune of Air'),
      ("Poudre de mana, manacier, tapis, plume et ficelle.",
       "Mana powder, manasteel, carpet, feather and string.")),
    q('mag_rune_mana', 'mag_autel', 'n', it('rune_mana'), ('Rune de mana', 'Rune of Mana'),
      ("Cinq lingots de manacier et une perle de mana. Elle anime les objets qui manient le mana lui-même.",
       "Five manasteel ingots and a mana pearl. It drives items that handle mana itself.")),
    q('mag_saisons', 'mag_rune_eau mag_rune_feu mag_rune_terre mag_rune_air', 'n',
      [it('rune_spring'), it('rune_summer'), it('rune_autumn'), it('rune_winter')], ('Les quatre saisons', 'The Four Seasons'),
      ("Deux runes d'éléments et des offrandes : printemps (eau, feu), été (terre, air), automne (feu, air), hiver (eau, terre).",
       "Two elemental runes plus offerings: spring (water, fire), summer (earth, air), autumn (fire, air), winter (water, earth).")),
    q('mag_peches', 'mag_saisons', 'g', [it('rune_wrath'), it('rune_gluttony'), it('rune_pride')], ('Les runes des péchés', 'Runes of Sins'),
      ("Le rang le plus haut : deux diamants de mana, une saison et un élément. Colère (hiver, terre), Gourmandise (hiver, feu), Orgueil (été, feu). Il y en a sept.",
       "The highest tier: two mana diamonds, a season and an element. Wrath (winter, earth), Gluttony (winter, fire), Pride (summer, fire). There are seven.")),
    q('mag_thermalis', 'mag_rune_terre mag_rune_feu', 'p', it('thermalily'), ('La thermalys', 'Thermalily'),
      ("Pétales rouge et orange, runes de terre et de feu. Elle avale un bloc de **lave** et produit fort, puis se repose un moment.",
       "Red and orange petals, runes of earth and fire. It swallows a block of **lava**, produces strongly, then rests a while.")),
    q('mag_rose_arcane', 'mag_rune_mana', 'p', it('rosa_arcana'), ('La rose arcanique', 'Rosa Arcana'),
      ("Pétales rose, violet et vert clair, rune de mana. Elle change en mana l'**expérience** : orbes, objets enchantés, ou la tienne.",
       "Pink, purple and lime petals, a rune of mana. It turns **experience** into mana: orbs, enchanted items, or yours.")),
    q('mag_gourmarylis', 'mag_saisons', 'n', it('gourmaryllis'), ('La gourmarylis', 'Gourmaryllis'),
      ("Rune du feu et de l'été. Elle digère la **nourriture** jetée près d'elle, un plat à la fois : ne la gave pas. Plus le plat nourrit, plus il rapporte.",
       "Runes of fire and summer. It digests **food** dropped nearby, one dish at a time: do not overfeed it. The more filling the dish, the more mana.")),
    q('mag_cocktail', 'mag_peches', 'n', it('entropinnyum'), ("L'entropinnyum", 'Entropinnyum'),
      ("Runes de colère et de feu. Une **TNT** qui explose près d'elle devient une énorme bouffée de mana, sans dégâts, tant que la fleur est vide.",
       "Runes of wrath and fire. **TNT** exploding next to it becomes a huge burst of mana, harmlessly, as long as the flower is empty.")),
    q('mag_soufflet', 'mag_rune_air', 'p', it('bellows'), ('Le soufflet', 'Manatide Bellows'),
      ("Vifbois, cuir et rune de l'air. Tourné vers un bassin, il accélère le remplissage de tes tablettes.",
       "Livingwood, leather and a rune of air. Facing a pool, it speeds up how fast it fills your tablets.")),
    q('mag_brasserie', 'mag_rune_mana', 'n', it('brewery'), ('L’alambic botanique', 'Botanical Brewery'),
      ("Alambic, viveroche, manacier et rune de mana. Avec une fiole de verre de mana et un diffuseur, elle prépare des **infusions** à plusieurs gorgées.",
       "Brewing stand, livingrock, manasteel and a rune of mana. With a managlass vial and a spreader, it makes multi-dose **brews**.")),
    q('mag_infusion', 'mag_brasserie', 'p', adv('botania:main/brew_pickup'), ('La première infusion', 'First Brew'),
      ("Pose une fiole dans la brasserie, ajoute les ingrédients d'une recette, laisse le mana faire. Les recettes sont dans la Lexica.",
       "Put a vial in the brewery, add a recipe's ingredients, let the mana work. The recipes are in the Lexica."),
      icon='botania:vial'),
]
GRID_RUNES = '''
. . soufflet
. rune_air thermalis
. rune_feu saisons gourmarylis
autel rune_eau . peches cocktail
. rune_terre
. rune_mana rose_arcane
. . brasserie infusion
'''

# ---------------------------------------------------------------- Botania : la flore active
FLORE = [
    q('mag_flore', 'mag_autel mag_bassin', 'p', ('check',), ('La flore au travail', 'Flowers at Work'),
      ("Les fleurs **actives** dépensent le mana d'un bassin proche pour travailler à ta place. Relie-les à la baguette si elles se trompent de bassin.",
       "**Functional** flowers spend mana from a nearby pool to work for you. Rebind them with the wand if they pick the wrong one."),
      icon='botania:mana_pool'),
    q('mag_racine', 'mag_flore', 'p', it('redstone_root', 8), ('La racine de redstone', 'Redstone Root'),
      ("Redstone et fougère (ou herbe haute). L'ingrédient des fleurs les plus habiles.",
       "Redstone and a fern (or tall grass). The ingredient of the cleverest flowers.")),
    q('mag_fleur_ramasse', 'mag_racine', 'n', it('hopperhock'), ('L’entunia', 'Hopperhock'),
      ("Rune de l'air. Elle ramasse les objets alentour et les range dans le coffre voisin ; un cadre sur le coffre filtre ce qu'il accepte.",
       "A rune of air. It picks up nearby items into an adjacent chest; an item frame on the chest filters what it takes.")),
    q('mag_fleur_pose', 'mag_racine', 'p', it('rannuncarpus'), ('La rannuncarpus', 'Rannuncarpus'),
      ("Rune de terre. Elle pose les blocs qui traînent sur le sol désigné par le bloc sous sa terre : cultures et arbres replantés.",
       "A rune of earth. It places dropped blocks onto the ground named by the block under its soil: crops and trees replanted.")),
    q('mag_fleur_pousse', 'mag_racine', 'p', it('agricarnation'), ("L'agricarnation", 'Agricarnation'),
      ("Rune du printemps. Elle change le mana en engrais et fait grandir les plantes autour d'elle.",
       "A rune of spring. It turns mana into fertiliser and speeds up nearby plants.")),
    q('mag_fleur_fleurs', 'mag_racine', 'p', it('jaded_amaranthus'), ("L'amarante de jade", 'Jaded Amaranthus'),
      ("Rune du printemps. Elle fait pousser sans fin des fleurs mystiques : tes pétales sont réglés.",
       "A rune of spring. It grows mystical flowers endlessly: your petal supply is sorted.")),
    q('mag_fleur_argile', 'mag_flore', 'p', it('clayconia'), ('L’argilonia', 'Clayconia'),
      ("Rune de terre. Elle humidifie le **sable** voisin et en tire des boules d'argile.",
       "A rune of earth. It moistens nearby **sand** into clay balls.")),
    q('mag_fleur_four', 'mag_flore', 'p', it('exoflame'), ("L'exoflamme", 'Exoflame'),
      ("Runes du feu et de l'été. Les fourneaux proches chauffent sans combustible, et plus vite.",
       "Runes of fire and summer. Nearby furnaces run without fuel, and faster.")),
    q('mag_fleur_soin', 'mag_flore', 'p', it('fallen_kanade'), ('L’angélique', 'Fallen Kanade'),
      ("Rune du printemps. Une aura de régénération pour les joueurs et les animaux apprivoisés : plante-la à la base.",
       "A rune of spring. A regeneration aura for players and tamed pets: plant it at home.")),
    q('mag_fleur_epine', 'mag_flore', 'p', it('bellethorn'), ('La bellépine', 'Bellethorne'),
      ("Pétales rouge et cyan. Elle blesse les créatures alentour (jamais les joueurs) : la base d'une ferme à butin.",
       "Red and cyan petals. It hurts nearby creatures (never players): the base of a loot farm.")),
    q('mag_fleur_amour', 'mag_fleur_soin', 'p', it('pollidisiac'), ('La pollidisiaque', 'Pollidisiac'),
      ("Runes de luxure et de feu. Elle nourrit les animaux avec les aliments jetés au sol : l'élevage se fait seul.",
       "Runes of lust and fire. It feeds animals with food dropped on the ground: breeding runs itself.")),
    q('mag_fleur_paix', 'mag_fleur_ramasse', 'p', it('solegnolia'), ('La solégnolïa', 'Solegnolia'),
      ("Elle bloque l'anneau d'aimantation dans son rayon, sans coûter de mana : tes machines gardent leurs objets.",
       "It blocks the magnet ring within its range at no mana cost: your machines keep their items.")),
    q('mag_manaetoile', 'mag_fleur_argile', 'p', it('manastar'), ('L’étoile de mana', 'Manastar'),
      ("Posée près d'un bassin, elle luit **rouge** quand il se vide et **bleu** quand il se remplit. Pratique pour régler une installation.",
       "Next to a pool, it glows **red** when it drains and **blue** when it fills. Handy for tuning a setup.")),
]
GRID_FLORE = '''
. . fleur_ramasse fleur_paix
. racine fleur_pose
. . fleur_pousse
. . fleur_fleurs
flore fleur_soin fleur_amour
. fleur_argile manaetoile
. fleur_four
. fleur_epine
'''

# ---------------------------------------------------------------- Botania : les objets
OBJETS = [
    q('mag_bibelots', 'mag_manaacier', 'p', ('check',), ('Les bibelots', 'Trinkets'),
      ("Anneaux, ceintures, pendentifs : ouvre l'inventaire des accessoires et porte-les. Les bâtons, eux, se tiennent en main et puisent dans ton mana.",
       "Rings, belts, pendants: open the accessory inventory and wear them. Rods are held in hand and draw on your mana."),
      icon='botania:bauble_box'),
    q('mag_boite', 'mag_bibelots', 'p', it('bauble_box'), ('La boîte à bibelots', 'Trinket Case'),
      ("Coffre, or et manacier : tous tes accessoires au même endroit.",
       "Chest, gold and manasteel: all your trinkets in one place.")),
    q('mag_sceptre_terre', 'mag_bibelots', 'p', it('dirt_rod'), ('Le bâton des terres', 'Rod of the Lands'),
      ("Terre, rune de terre et brindille : il crée des blocs de terre à partir de mana. Fini les poches pleines de remblai.",
       "Dirt, a rune of earth and a twig: it conjures dirt from mana. No more pockets full of fill.")),
    q('mag_sceptre_eau', 'mag_bibelots', 'p', it('water_rod'), ('Le bâton des mers', 'Rod of the Seas'),
      ("Fiole d'eau, rune de l'eau et brindille : de l'eau partout, y compris pour remplir l'apothicaire.",
       "Water bottle, rune of water and a twig: water anywhere, including for the apothecary.")),
    q('mag_sceptre_feu', 'mag_bibelots', 'p', it('smelt_rod'), ('Le bâton des fontes', 'Rod of the Molten Core'),
      ("Bâton de blaze, rune du feu et brindille : vise un bloc pour le cuire sur place.",
       "Blaze rod, rune of fire and a twig: aim at a block to smelt it in place.")),
    q('mag_sceptre_ciel', 'mag_bibelots', 'p', it('tornado_rod'), ('Le bâton des cieux', 'Rod of the Skies'),
      ("Plume, rune de l'air et brindille : un grand bond porté par le vent, pour franchir un ravin.",
       "Feather, rune of air and a twig: a great wind-borne leap, to clear a ravine.")),
    q('mag_sourcier', 'mag_bibelots', 'p', it('divining_rod'), ('Le bâton des visions', 'Divining Rod'),
      ("Diamants de mana et brindille : il fait apparaître un instant les minerais à travers la roche.",
       "Mana diamonds and a twig: it briefly reveals ores through the rock.")),
    q('mag_anneau_mineur', 'mag_sceptre_terre', 'p', it('mining_ring'), ('Anneau de célérité', 'Ring of the Mantle'),
      ("Rune de terre, manacier et pioche en or : tu mines plus vite tant qu'il a du mana.",
       "Rune of earth, manasteel and a golden pickaxe: you mine faster while it has mana.")),
    q('mag_ceinture', 'mag_sceptre_ciel', 'p', it('travel_belt'), ('Ceinture du voyageur', "Sojourner's Sash"),
      ("Runes de l'air et de la terre, cuir et manacier : tu marches plus vite et montes les blocs sans sauter.",
       "Runes of air and earth, leather and manasteel: you walk faster and step up blocks without jumping.")),
    q('mag_pendentif_air', 'mag_sceptre_ciel', 'p', it('cloud_pendant'), ('Pendentif nuagique', 'Cirrus Amulet'),
      ("Runes de l'air et de l'automne : un saut supplémentaire en l'air.",
       "Runes of air and autumn: an extra jump in mid-air.")),
    q('mag_pendentif_feu', 'mag_sceptre_feu', 'p', it('lava_pendant'), ('Pendentif magmatique', 'Pyroclast Pendant'),
      ("Runes du feu et de l'été : tu ne crains plus les flammes.",
       "Runes of fire and summer: you no longer fear flames.")),
    q('mag_anneau_mer', 'mag_sceptre_eau', 'p', it('water_ring'), ('Anneau aquatique', 'Ring of Chordata'),
      ("Cœur de la mer, morue, poisson-globe et rune de l'eau : l'eau devient ton élément.",
       "Heart of the sea, cod, pufferfish and a rune of water: water becomes your element.")),
    q('mag_canon', 'mag_sourcier', 'p', it('mana_gun'), ('Le pistolet à mana', 'Mana Blaster'),
      ("Rune de mana, diffuseur à impulsion, TNT, vifbois et diamant de mana. Il tire des salves, et accepte les lentilles.",
       "Rune of mana, pulse spreader, TNT, livingwood and a mana diamond. It fires bursts and accepts lenses.")),
    q('mag_aureole', 'mag_boite', 'p', it('crafting_halo'), ('Le halo artisanal', 'Assembly Halo'),
      ("Établi, manacier et perle : un établi qui te suit et garde tes dernières recettes.",
       "Crafting table, manasteel and a pearl: a table that follows you and remembers your recipes.")),
    q('mag_herbe', 'mag_sceptre_terre', 'p', it('grass_seeds', 4), ("Les graines d'herbage", 'Pasture Seeds'),
      ("De l'herbe haute infusée. Semées sur de la terre, elles l'habillent d'herbe en un instant.",
       "Infused tall grass. Sown on dirt, they cover it with grass in a moment.")),
]
GRID_OBJETS = '''
. . anneau_mineur
. sceptre_terre herbe
. sceptre_eau anneau_mer
bibelots boite aureole
. sceptre_feu pendentif_feu
. sceptre_ciel ceinture
. . pendentif_air
. sourcier canon
'''

# ---------------------------------------------------------------- Botania : Terrasteel et Alfheim
ALFHEIM = [
    q('mag_etincelle', 'mag_autel mag_diamant', 'n', it('spark', 4), ('Les étincelles', 'Sparks'),
      ("Poudre de blaze, pépite d'or et pétale. Posées sur un bassin et un autre bloc, elles transfèrent le mana à toute vitesse.",
       "Blaze powder, gold nugget and a petal. Placed on a pool and another block, they move mana at great speed.")),
    q('mag_plaque', 'mag_etincelle', 'n', it('terra_plate'), ('La plaque terrestre', 'Terrestrial Plate'),
      ("Lapis, manacier et cinq runes (quatre éléments et mana). Pose-la sur un **damier** de lapis et de viveroche, avec des étincelles pour l'alimenter.",
       "Lapis, manasteel and five runes (four elements and mana). Put it on a **checkerboard** of lapis and livingrock, fed by sparks.")),
    q('mag_terrasteel', 'mag_plaque', 'g', it('terrasteel_ingot'), ('Le terracier', 'Terrasteel'),
      ("Jette sur la plaque un lingot de manacier, une perle et un diamant de mana. Il faut environ un demi-bassin. Ne ramasse rien avant la fin, ou le mana est perdu.",
       "Toss a manasteel ingot, a pearl and a mana diamond on the plate. It takes about half a pool. Pick nothing up early or the mana is lost.")),
    q('mag_lame', 'mag_terrasteel', 'p', it('terra_sword'), ('La lame Terra', 'Terra Blade'),
      ("Terracier et brindille. À pleine charge, elle projette une vague de mana à distance.",
       "Terrasteel and a twig. Fully charged, it throws a wave of mana from afar.")),
    q('mag_briseuse', 'mag_terrasteel', 'p', it('terra_pick'), ('Destructeur Terra', 'Terra Shatterer'),
      ("Terracier, brindille et tablette. Nourrie de mana, elle monte en rang et creuse des zones entières.",
       "Terrasteel, a twig and a tablet. Fed with mana, it ranks up and digs whole areas.")),
    q('mag_coeur', 'mag_terrasteel', 'n', it('alfheim_portal'), ('Le vifbois sigillaire', 'Elven Gateway Core'),
      ("Des pépites de terracier et du vifbois. Le centre de la porte d'Alfheim.",
       "Terrasteel nuggets and livingwood. The heart of the gate to Alfheim.")),
    q('mag_pylone_mana', 'mag_terrasteel', 'n', it('natura_pylon', 2), ('Les pylônes natura', 'Natura Pylons'),
      ("Pylône de mana (diamant, or, acier), œil de l'Ender et pépites de terracier. Il en faut deux, chacun posé au-dessus d'un bassin.",
       "Mana pylon (diamond, gold, manasteel), an eye of ender and terrasteel nuggets. You need two, each above a pool.")),
    q('mag_portail', 'mag_coeur mag_pylone_mana', 'g', adv('botania:main/elf_portal_open'), ('La porte des Elfes', 'The Elven Gate'),
      ("Cadre de vifbois (dont 3 luisants), vifbois sigillaire, deux bassins **pleins** sous pylônes, puis la baguette au centre. La Lexica montre le plan exact.",
       "A livingwood frame (3 glimmering), the core, two **full** pools under pylons, then your wand on the core. The Lexica shows the exact layout."),
      icon='botania:alfheim_portal'),
    q('mag_boisreve', 'mag_portail', 'p', it('dreamwood_log', 16), ('Le boisrêve', 'Dreamwood'),
      ("Les Elfes échangent : jette du vifbois dans le portail. Ce bois conduit le mana bien mieux.",
       "The Elves trade: throw livingwood into the portal. This wood carries mana far better.")),
    q('mag_elementium', 'mag_portail', 'g', it('elementium_ingot', 16), ("L'élémentium", 'Elementium'),
      ("Deux lingots de manacier jetés dans le portail en rendent un d'élémentium.",
       "Two manasteel ingots thrown into the portal give back one elementium ingot.")),
    q('mag_poussiere', 'mag_portail', 'p', it('pixie_dust', 8), ('La poudre féerique', 'Pixie Dust'),
      ("Une perle de mana dans le portail. Elle ouvre les fleurs elfiques.",
       "A mana pearl into the portal. It unlocks the elven flowers.")),
    q('mag_dragonite', 'mag_portail', 'p', it('dragonstone', 4), ('La dragonite', 'Dragonstone'),
      ("Un diamant de mana dans le portail. La gemme des relais de l'Ender et des bâtons puissants.",
       "A mana diamond into the portal. The gem of ender devices and powerful rods.")),
    q('mag_diffuseur_elfe', 'mag_boisreve mag_elementium', 'n', it('elven_spreader'), ('Le diffuseur elfique', 'Elven Spreader'),
      ("Boisrêve et élémentium : des salves plus grosses, plus rapides, qui perdent moins de mana en route.",
       "Dreamwood and elementium: bigger, faster bursts that lose less mana on the way.")),
    q('mag_armure_elfe', 'mag_elementium', 'n', [it('elementium_helmet'), it('elementium_chestplate'), it('elementium_leggings'), it('elementium_boots')],
      ("Armure d'élémentium", 'Elementium Armor'),
      ("La tenue elfique : elle appelle des fées pour te défendre. Le Gardien de Gaïa t'attend.",
       "The elven outfit: it calls pixies to defend you. The Gaia Guardian awaits.")),
    q('mag_kekimurus', 'mag_poussiere', 'p', it('kekimurus'), ('La gatorchidée', 'Kekimurus'),
      ("Rune de gourmandise et poudre féerique. Elle mange les **gâteaux** posés à côté et en tire beaucoup de mana.",
       "Rune of gluttony and pixie dust. It eats **cakes** placed beside it and yields a lot of mana.")),
    q('mag_orechid', 'mag_poussiere', 'n', it('orechid'), ('Le jasminerai', 'Orechid'),
      ("Runes d'orgueil et d'avarice, poudre féerique, racine de redstone. Avec du mana, elle change la **pierre** voisine en minerais.",
       "Runes of pride and greed, pixie dust, redstone root. With mana, it turns nearby **stone** into ores.")),
]
GRID_ALFHEIM = '''
. . . lame
. . . briseuse . boisreve diffuseur_elfe
etincelle plaque terrasteel coeur portail elementium armure_elfe
. . . pylone_mana . poussiere kekimurus
. . . . . dragonite orechid
'''

# ---------------------------------------------------------------- Botania : Gaïa et l'Ender
GAIA = [
    q('mag_air_ender', 'mag_dragonite', 'n', it('ender_air_bottle', 4), ('L’air du néant', 'Ender Air'),
      ("Dans l'**End**, clic droit dans le vide avec des bouteilles en verre. Cet air entre dans toute la magie de l'espace.",
       "In the **End**, right-click the air with glass bottles. This air goes into all spatial magic.")),
    q('mag_pylone_gaia', 'mag_elementium mag_poussiere', 'n', it('gaia_pylon', 4), ('Les pylônes de Gaïa', 'Gaia Pylons'),
      ("Élémentium, poudre féerique et pylône de mana. Quatre autour d'une balise forment l'autel du rituel.",
       "Elementium, pixie dust and a mana pylon. Four around a beacon form the ritual altar.")),
    q('mag_gaia', 'mag_pylone_gaia', 'f', ('kill', 'botania:doppleganger', 1), ('Le Gardien de Gaïa', 'Gaia Guardian'),
      ("Balise active, quatre pylônes, puis accroupi + clic sur la balise avec un lingot de terracier. Viens équipé ; l'effet de la balise sera coupé.",
       "Active beacon, four pylons, then sneak-click the beacon with a Terrasteel ingot. Come equipped; the beacon effect is cut off."),
      icon='botania:gaia_head'),
    q('mag_esprit', 'mag_gaia', 'n', it('life_essence', 8), ('Les esprits de Gaïa', 'Gaia Spirits'),
      ("La récompense du rituel. Recommence-le : les objets les plus puissants en demandent beaucoup.",
       "The ritual's reward. Run it again: the strongest items demand plenty.")),
    q('mag_lingot_gaia', 'mag_esprit', 'g', it('gaia_ingot'), ('Le lingot de Gaïa', 'Gaia Spirit Ingot'),
      ("Quatre esprits autour d'un lingot de terracier. Offert à la balise, il invoque un Gardien **renforcé**, au butin bien meilleur.",
       "Four spirits around a Terrasteel ingot. Offered to the beacon, it summons an **empowered** Guardian with far better loot.")),
    q('mag_tiare', 'mag_esprit mag_air_ender', 'f', it('flight_tiara'), ('La tiare des Flügel', 'Flügel Tiara'),
      ("Air du néant, plume, élémentium et esprits de Gaïa : le **vol**, tant qu'il reste du mana et que la jauge n'est pas vide.",
       "Ender air, feather, elementium and Gaia spirits: **flight**, while you have mana and the flight bar holds.")),
    q('mag_dandelion', 'mag_esprit', 'n', it('dandelifeon'), ('La dandevie', 'Dandelifeon'),
      ("La fleur la plus rentable : un automate cellulaire sur un carré de 25 blocs, cadencé par redstone. Un vrai casse-tête.",
       "The most efficient flower: a cellular automaton on a 25-block square, clocked by redstone. A true puzzle.")),
    q('mag_cage', 'mag_esprit mag_air_ender', 'p', it('spawner_mover'), ('Assembleur de vie', 'Life Aggregator'),
      ("Air du néant, dragonite, élémentium et esprit : il emporte un générateur de monstres entier.",
       "Ender air, dragonstone, elementium and a spirit: it picks up a whole mob spawner.")),
    q('mag_diffuseur_gaia', 'mag_esprit', 'p', it('gaia_spreader'), ('Le diffuseur de Gaïa', 'Gaia Spreader'),
      ("Diffuseur elfique, dragonite et esprit : l'étalon des diffuseurs.",
       "An elven spreader, dragonstone and a spirit: the gold standard of spreaders.")),
    q('mag_fil_rouge', 'mag_air_ender', 'p', it('red_string', 4), ('La ficelle rouge', 'Red String'),
      ("Ficelle, bloc de redstone, poudre féerique et air du néant. Les blocs à ficelle rouge agissent sur un autre bloc, à environ huit blocs.",
       "String, redstone block, pixie dust and ender air. Red-stringed blocks act on another block about eight blocks away.")),
    q('mag_corporea', 'mag_air_ender', 'n', it('corporea_spark', 4), ('Le réseau corporea', 'Corporea'),
      ("Étincelle, poudre féerique et air du néant. Posées sur des coffres, elles mettent les stocks en réseau. Il faut une étincelle maîtresse.",
       "Spark, pixie dust and ender air. Placed on chests, they network your storage. One master spark is required.")),
    q('mag_index', 'mag_corporea', 'n', it('corporea_index'), ("L'index corporea", 'Corporea Index'),
      ("Demande un objet dans la discussion, près de l'index : le réseau te l'apporte.",
       "Ask for an item in chat next to the index: the network brings it to you.")),
    q('mag_luminiseur', 'mag_fil_rouge', 'p', it('light_relay', 2), ('Les luminiseurs', 'Luminizers'),
      ("Ficelle rouge, dragonite et glowstone. Relie-les à la baguette : un trajet de lumière te transporte.",
       "Red string, dragonstone and glowstone. Bind them with the wand: a trail of light carries you.")),
]
GRID_GAIA = '''
. fil_rouge luminiseur . cage
air_ender corporea index
. . . . . tiare
. pylone_gaia gaia esprit lingot_gaia
. . . . dandelion
. . . . diffuseur_gaia
'''

# ---------------------------------------------------------------- Wizardry : l'apprenti
ARCANES = [
    q('mag_cristal', '', 'n', wz('magic_crystal', 8), ('Les cristaux magiques', 'Magic Crystals'),
      ("Mine le **minerai de cristal** ou broie des **fleurs cristallines**. Tout l'art des sorciers se paie en cristaux.",
       "Mine **crystal ore** or craft **crystal flowers** down. All of wizardry is paid for in crystals.")),
    q('mag_baguette_novice', 'mag_cristal', 'n', wz('wand_novice'), ('Ta première baguette', 'Your First Wand'),
      ("Pépite d'or, bâton et cristal. Elle lance les sorts qu'on lui lie et progresse en s'en servant.",
       "Gold nugget, stick and crystal. It casts the spells bound to it and grows as you use it.")),
    q('mag_atelier_arcane', 'mag_cristal', 'g', wz('arcane_workbench'), ('La table des arcanes', 'Arcane Workbench'),
      ("Pierre, lapis, or, tapis et cristaux. C'est ici qu'on lie les sorts à la baguette, qu'on la recharge en cristaux et qu'on pose ses améliorations.",
       "Stone, lapis, gold, carpet and crystals. Here you bind spells to your wand, refill it with crystals and fit upgrades.")),
    q('mag_livre', 'mag_cristal', 'p', wz('spell_book'), ('Les livres de sorts', 'Spell Books'),
      ("Un livre et quatre cristaux. Les plus puissants se trouvent dans les coffres et chez les sorciers, pas dans la grille.",
       "A book and four crystals. The mighty ones are found in chests and from wizards, not in the grid.")),
    q('mag_fiole', 'mag_baguette_novice', 'p', wz('mana_flask_medium', 2), ('Les fioles de mana', 'Mana Flasks'),
      ("Une bouteille et des cristaux. En inventaire, elles rendent du mana à la baguette ou à l'armure.",
       "A bottle and crystals. Carried, they restore mana to your wand or armor.")),
    q('mag_parchemin', 'mag_atelier_arcane', 'p', adv('ebwizardry:enchant_scroll'), ('Les parchemins', 'Spell Scrolls'),
      ("Papier et ficelle font un **parchemin vierge** ; la table des arcanes y inscrit un sort. Utile en secours, sans baguette.",
       "Paper and string make a **blank scroll**; the arcane workbench writes a spell on it. A handy backup without a wand."),
      icon='ebwizardry:blank_scroll'),
    q('mag_soie', 'mag_cristal', 'p', wz('magic_silk', 16), ('La soie magique', 'Magical Silk'),
      ("Ficelle et quatre cristaux. Le tissu des robes de sorcier.",
       "String and four crystals. The cloth of wizard robes.")),
    q('mag_robe', 'mag_soie', 'n', [wz('wizard_hat'), wz('wizard_robe'), wz('wizard_leggings'), wz('wizard_boots')],
      ('La tenue de sorcier', 'Wizard Outfit'),
      ("Chapeau, robe, jambières et bottes. Chaque pièce garde sa réserve de mana, que les fioles rechargent.",
       "Hat, robe, leggings and boots. Each piece keeps its own mana reserve, refilled by flasks.")),
    q('mag_tour', 'mag_baguette_novice', 'p', ('structure', 'ebwizardry:wizard_tower'), ('La tour du sorcier', 'Wizard Tower'),
      ("Des tours se dressent dans le monde. Leur habitant commerce ; leurs coffres cachent des livres et des améliorations.",
       "Towers stand out in the world. Their owner trades; their chests hide books and upgrades."),
      icon='ebwizardry:wizard_handbook'),
    q('mag_troc', 'mag_tour', 'p', adv('ebwizardry:wizard_trade'), ('Marchander la magie', 'Magic Dealing'),
      ("Achète quelque chose à un sorcier. Ne le frappe pas : il s'en souvient.",
       "Buy something from a wizard. Do not hit them: they remember."),
      icon='ebwizardry:spell_book'),
    q('mag_decouvrir', 'mag_livre', 'p', adv('ebwizardry:discover_spell'), ('Essais et erreurs', 'Trial and Error'),
      ("Un sort inconnu ne dit pas son nom. Le lancer le révèle, mais il peut se retourner contre toi.",
       "An unknown spell keeps its name. Casting it reveals it, but it can backfire."),
      icon='ebwizardry:spell_book'),
    q('mag_identifier', 'mag_decouvrir', 'p', wz('identification_scroll'), ('Identifier sans risque', 'Identification'),
      ("Le parchemin d'identification, trouvé dans les coffres, lit un livre inconnu sans jouer ta vie.",
       "The scroll of identification, found in chests, reads an unknown book without gambling your life.")),
    q('mag_apprenti', 'mag_baguette_novice mag_tour', 'g', adv('ebwizardry:apprentice'), ("L'apprenti sorcier", "Wizard's Apprentice"),
      ("Sers-toi beaucoup de ta baguette, puis applique un **tome des arcanes** (trouvé dans les coffres) : elle passe au rang d'apprenti.",
       "Use your wand a lot, then apply a **tome of arcana** (found in chests): it reaches apprentice rank."),
      icon='ebwizardry:arcane_tome_apprentice'),
    q('mag_mage_noir', 'mag_tour', 'p', ('kill', 'ebwizardry:evil_wizard', 3), ('Magiciens maléfiques', 'Evil Wizards'),
      ("Certains sorciers ont mal tourné. Abats-en trois : leurs sorts sont vifs, garde tes distances ou ton bouclier.",
       "Some wizards went bad. Defeat three: their spells are quick, keep your distance or your shield up."),
      icon='ebwizardry:wand_apprentice'),
]
GRID_ARCANES = '''
. soie robe
. . . troc
. baguette_novice tour mage_noir
. . fiole apprenti
cristal atelier_arcane parchemin
. livre decouvrir identifier
'''

# ---------------------------------------------------------------- Wizardry : le grimoire
GRIMOIRE = [
    q('mag_remanents', 'mag_apprenti', 'n', ('kill', 'ebwizardry:remnant', 5), ('Les rémanences', 'Remnants'),
      ("Des **rémanences** élémentaires gardent les **obélisques**. Détruis-en cinq : elles laissent une poussière spectrale de leur élément.",
       "Elemental spirits guard the **obelisks**. Destroy five: they leave spectral dust of their element."),
      icon='ebwizardry:spectral_dust'),
    q('mag_poussiere_feu', 'mag_remanents', 'p', wz('spectral_dust_fire', 4), ('La poussière de feu', 'Fiery Dust'),
      ("Cherche un obélisque de feu et ses rémanences. Chaque élément a sa poussière ; commence par le feu.",
       "Find a fiery obelisk and its remnants. Each element has its dust; start with fire.")),
    q('mag_bibliotheque', 'mag_apprenti', 'n', ('structure', 'ebwizardry:library_ruins'), ('La bibliothèque', 'Library Ruins'),
      ("Des ruines, parfois enterrées, gardent des rayonnages et un **autel d'infusion** avec ses réceptacles.",
       "Ruins, sometimes buried, hold shelves and an **imbuement altar** with its receptacles."),
      icon='ebwizardry:oak_bookshelf'),
    q('mag_receptacle', 'mag_bibliotheque', 'p', wz('receptacle', 4), ('Les réceptacles', 'Receptacles'),
      ("Or et pot de fleurs. Quatre réceptacles chargés de poussière entourent l'autel.",
       "Gold and a flower pot. Four receptacles filled with dust surround the altar.")),
    q('mag_imbuement', 'mag_receptacle mag_poussiere_feu', 'g', adv('ebwizardry:restore_imbuement_altar'), ("Rallumer l'autel", 'Relight the Altar'),
      ("Redonne vie à un autel avec ses quatre réceptacles garnis de poussière. Il infuse l'objet posé en son centre.",
       "Bring an altar back to life with four receptacles filled with dust. It imbues whatever sits at its centre."),
      icon='ebwizardry:imbuement_altar'),
    q('mag_cristal_element', 'mag_imbuement', 'p', wz('magic_crystal_fire', 4), ('Les cristaux de feu', 'Fiery Crystals'),
      ("Un cristal magique au centre, quatre poussières de feu autour. Même principe pour les six autres éléments.",
       "A magic crystal in the middle, four fire dusts around. Same for the six other elements.")),
    q('mag_baguette_element', 'mag_cristal_element', 'n', wz('wand_novice_fire'), ('La baguette ardente', 'Wand of Embers'),
      ("Pépite d'or, bâton et cristal élémentaire. Les sorts de son élément y sont plus forts.",
       "Gold nugget, stick and an elemental crystal. Spells of its element hit harder.")),
    q('mag_armure_element', 'mag_imbuement', 'n', adv('ebwizardry:create_elemental_armor'), ("L'armure élémentaire", 'Elemental Armor'),
      ("Une pièce de sorcier au centre, quatre poussières autour : elle prend l'élément et le renforce.",
       "A wizard piece in the middle, four dusts around: it takes on the element and boosts it."),
      icon='ebwizardry:wizard_hat_fire'),
    q('mag_grimoire_abime', 'mag_imbuement', 'p', adv('ebwizardry:restore_ruined_book'), ('Le grimoire abîmé', 'Ruined Spell Book'),
      ("Les livres abîmés se restaurent sur l'autel avec de la poussière spectrale. Il en sort parfois un sort rare.",
       "Ruined books are restored on the altar with spectral dust. Sometimes a rare spell comes out."),
      icon='ebwizardry:ruined_spell_book'),
    q('mag_grand_cristal', 'mag_bibliotheque', 'p', wz('magic_crystal_grand', 2), ('Les grands cristaux', 'Grand Crystals'),
      ("On les trouve dans les coffres des donjons, des obélisques et des sanctuaires.",
       "Found in the chests of dungeons, obelisks and shrines.")),
    q('mag_pupitre', 'mag_grand_cristal', 'p', adv('ebwizardry:craft_lectern'), ("L'encyclopédie", 'Arcane Encyclopedia'),
      ("Bois doré, grand cristal et livre : le pupitre recense tes sorts et aide à retrouver les livres.",
       "Gilded wood, a grand crystal and a book: the lectern lists your spells and helps locate books."),
      icon='ebwizardry:oak_lectern'),
    q('mag_amelioration', 'mag_baguette_element', 'p', adv('ebwizardry:special_upgrade'), ('Bricolage arcanique', 'Arcane Tinkering'),
      ("Pose une amélioration de baguette (réserve, portée, durée...) à la table des arcanes. Elles se trouvent dans les coffres.",
       "Fit a wand upgrade (storage, range, duration...) at the workbench. They are found in chests."),
      icon='ebwizardry:storage_upgrade'),
    q('mag_sanctuaire', 'mag_armure_element', 'n', adv('ebwizardry:visit_shrine'), ('Les sanctuaires', 'Shrines'),
      ("Entre dans un **sanctuaire** et réveille sa magie. Derrière ses protections dorment anneaux, amulettes et charmes aux pouvoirs uniques.",
       "Enter a **shrine** and awaken its magic. Behind its wards sleep rings, amulets and charms with unique powers."),
      icon='ebwizardry:ring_condensing'),
    q('mag_avance', 'mag_baguette_element', 'g', adv('ebwizardry:advanced'), ('La baguette avancée', 'Advanced Wand'),
      ("Continue à faire progresser ta baguette et applique un tome plus puissant.",
       "Keep growing your wand and apply a stronger tome."),
      icon='ebwizardry:arcane_tome_advanced'),
    q('mag_maitre', 'mag_avance mag_amelioration', 'f', adv('ebwizardry:master'), ("L'archimage", 'Arcane Master'),
      ("La baguette de **maître** : les plus grands sorts s'ouvrent à toi. Les Étoiles elles-mêmes prennent note.",
       "The **master** wand: the greatest spells open to you. The Stars themselves take note."),
      icon='ebwizardry:wand_master'),
]
GRID_GRIMOIRE = '''
. grand_cristal pupitre
bibliotheque receptacle . grimoire_abime
remanents poussiere_feu imbuement armure_element sanctuaire
. . . cristal_element baguette_element avance maitre
. . . . . amelioration
'''

# ---------------------------------------------------------------- Enchantement
ENCHANT = [
    q('mag_table', '', 'n', mc('enchanting_table'), ("La table d'enchantement", 'Enchanting Table'),
      ("Livre, diamants et obsidienne. Avec Apotheosis, elle suit trois forces : **Eterna** (le niveau), **Quanta** (le hasard), **Arcana** (la rareté).",
       "Book, diamonds and obsidian. With Apotheosis it follows three forces: **Eterna** (level), **Quanta** (chaos), **Arcana** (rarity).")),
    q('mag_rayons', 'mag_table', 'p', mc('bookshelf', 15), ('Quinze bibliothèques', 'Fifteen Bookshelves'),
      ("Quinze bibliothèques autour de la table, à un bloc de distance, ouvrent le niveau 30.",
       "Fifteen bookshelves around the table, one block away, open level 30.")),
    q('mag_enchanter', 'mag_table', 'p', adv('minecraft:story/enchant_item'), ('Enchanter', 'Enchant an Item'),
      ("Dépense niveaux et lapis sur un objet. Le point d'interrogation de la table montre ce qui peut tomber.",
       "Spend levels and lapis on an item. The question mark in the table shows what can drop."),
      icon='minecraft:lapis_lazuli'),
    q('mag_enclume', 'mag_enchanter', 'p', mc('anvil'), ("L'enclume", 'Anvil'),
      ("Combine objets et livres. Avec Apotheosis, une toile d'araignée y retire tous les enchantements d'un objet.",
       "Combine items and books. With Apotheosis, a cobweb there strips every enchantment from an item.")),
    q('mag_desenchant', 'mag_enclume', 'p', it('enchantment_edit_table', 1, 'editenchanting'), ('Désenchanter', 'Disenchanting Table'),
      ("Quartz sculpté, livre, diamant, lapis et obsidienne en blocs. Elle reprend les enchantements d'un objet pour les mettre sur un livre.",
       "Chiseled quartz, book, diamond, lapis and obsidian blocks. It moves an item's enchantments onto a book.")),
    q('mag_enchanteur', 'mag_enchanter', 'p', it('enchanter', 1, 'enhanced_enchanting'), ("L'enchanteur choisi", 'The Enchanter'),
      ("Table d'enchantement, bloc d'or et émeraude. On y règle soi-même le niveau ; trop haut, il peut ne rien donner.",
       "Enchanting table, gold block and emerald. You set the level yourself; too high may give nothing.")),
    q('mag_nether', 'mag_rayons', 'n', ap('hellshelf', 6), ("Bibliothèques d'Enfer", 'Hellshelves'),
      ("Briques du Nether, bâton de blaze et bibliothèque. Elles poussent la table au-delà du niveau 30, jusqu'à 45.",
       "Nether bricks, a blaze rod and a bookshelf. They push the table past level 30, up to 45.")),
    q('mag_mer', 'mag_rayons', 'p', ap('seashelf', 6), ('Bibliothèques marines', 'Seashelves'),
      ("La voie de l'océan, en prismarine : même Eterna que celles de l'Enfer, mais de l'Arcana au lieu du Quanta.",
       "The ocean route, in prismarine: same Eterna as hellshelves, but Arcana instead of Quanta.")),
    q('mag_infuse', 'mag_nether', 'n', ap('infused_hellshelf', 4), ("L'infusion", 'Infusion Enchanting'),
      ("La table sait aussi **fabriquer** : pose une bibliothèque de l'Enfer dans l'emplacement, avec 22,5 d'Eterna et 30 de Quanta, et prends la troisième case.",
       "The table can also **craft**: place a hellshelf in the slot with 22.5 Eterna and 30 Quanta, then take the third option.")),
    q('mag_biblio_ench', 'mag_infuse', 'g', ap('library'), ('La grande bibliothèque', 'Enchantment Library'),
      ("Coffres de l'Ender, bibliothèques infusées et table. Elle absorbe tes livres en points et te rend le niveau voulu.",
       "Ender chests, infused shelves and a table. It absorbs books as points and gives back the level you want.")),
    q('mag_tome', 'mag_infuse', 'p', ap('scrap_tome'), ('Démantèlement', 'Tome of Scrapping'),
      ("Le livre de démantèlement, combiné à un objet à l'enclume, il détruit l'objet et rend la moitié de ses enchantements en livre.",
       "Combined with an item on an anvil, it destroys the item and returns half its enchantments as a book.")),
    q('mag_profonde', 'mag_infuse', 'g', ap('deepshelf'), ('Bibliothèque profonde', 'Deepshelf'),
      ("Fais une bibliothèque profonde dormante (ardoise des abîmes et livres), puis infuse-la : 30 d'Eterna, 40 de Quanta, 40 d'Arcana. Niveau 70 en vue.",
       "Craft a dormant deepshelf (deepslate and books), then infuse it: 30 Eterna, 40 Quanta, 40 Arcana. Level 70 in sight.")),
    q('mag_tresor', 'mag_profonde', 'p', ap('treasure_shelf'), ('Les trésors arcaniques', 'Treasure Shelf'),
      ("Blocs d'or, d'émeraude, diamants et bibliothèque profonde : les enchantements **trésor** apparaissent à la table (malédictions comprises).",
       "Gold and emerald blocks, diamonds and a deepshelf: **treasure** enchantments show up at the table (curses included).")),
    q('mag_souffle', 'mag_profonde', 'n', ap('infused_breath', 3), ('Le souffle infusé', 'Infused Breath'),
      ("Du souffle de dragon à la table : 40 d'Eterna, 60 d'Arcana, et très peu de Quanta (15 à 25).",
       "Dragon's breath in the table: 40 Eterna, 60 Arcana, and very little Quanta (15 to 25).")),
    q('mag_fin', 'mag_souffle', 'f', ap('endshelf', 4), ("Bibliothèques de l'End", 'Endshelves'),
      ("Pierre de l'End, souffle infusé, bibliothèque et perle : le niveau 90. Au-delà, il faut une tête de dragon.",
       "End stone, infused breath, bookshelf and pearl: level 90. Beyond that, you need a dragon head.")),
]
GRID_ENCHANT = '''
. . nether infuse biblio_ench
. rayons mer . tome
. . . . profonde tresor
table . . . . souffle fin
. enchanter enclume desenchant
. . enchanteur
'''

# ---------------------------------------------------------------- Apotheosis : gemmes et affixes
GEMMES = [
    q('mag_affixe', '', 'n', adv('apotheosis:affix/root'), ('Les objets à affixes', 'Affix Items'),
      ("Coffres et boss donnent des équipements aux noms étranges : leurs **affixes** sont des bonus, d'autant plus forts que la rareté est haute.",
       "Chests and bosses drop oddly named gear: its **affixes** are bonuses, stronger the rarer the item."),
      icon='apotheosis:common_material'),
    q('mag_gemme', 'mag_affixe', 'n', ap('gem'), ('Les gemmes', 'Apothic Gems'),
      ("Trouvées dans les coffres. Serties dans un objet à emplacement, elles donnent un bonus qui dépend de la pièce.",
       "Found in chests. Socketed into an item with a slot, they grant a bonus that depends on the piece.")),
    q('mag_boss', 'mag_affixe', 'n', adv('apotheosis:affix/boss'), ('Les boss errants', 'Apothic Bosses'),
      ("Un son, un faisceau de lumière : un boss vient d'apparaître. Il laisse à coup sûr un objet à affixes.",
       "A sound, a beam of light: a boss has appeared. It always drops an affix item."),
      icon='minecraft:diamond_sword'),
    q('mag_gpoussiere', 'mag_gemme', 'p', ap('gem_dust', 8), ('La poussière de gemme', 'Gem Dust'),
      ("Jette une gemme au sol et laisse tomber une **enclume** dessus.",
       "Drop a gem on the ground and let an **anvil** fall on it.")),
    q('mag_recycleur', 'mag_gpoussiere', 'n', ap('salvaging_table'), ('La récupération', 'Salvaging Table'),
      ("Table de forgeron, cuivre, lave, pioche, hache et poussière de gemme. Elle démonte les objets à affixes en matériaux de rareté.",
       "Smithing table, copper, lava, pickaxe, axe and gem dust. It breaks affix items into rarity materials.")),
    q('mag_materiaux', 'mag_recycleur', 'p', ap('common_material', 16), ('Les matériaux', 'Rarity Materials'),
      ("Chaque rareté récupérée rend le sien. Ils payent la recréation, la taille des gemmes et les sceaux.",
       "Each salvaged rarity yields its own. They pay for reforging, gem cutting and sigils.")),
    q('mag_ardoise', 'mag_gpoussiere', 'p', ap('gem_fused_slate', 4), ("L'ardoise gemmée", 'Gem-Fused Slate'),
      ("Ardoise des abîmes et poussière de gemme : le support des sceaux.",
       "Deepslate and gem dust: the base of sigils.")),
    q('mag_reforge', 'mag_recycleur', 'n', ap('simple_reforging_table'), ('La recréation simple', 'Simple Reforging'),
      ("Fer, table d'enchantement, pierre lisse et poussière. Elle tire de **nouveaux affixes** sur n'importe quel objet, jusqu'à la rareté Rare.",
       "Iron, enchanting table, smooth stone and dust. It rolls **new affixes** on any item, up to Rare.")),
    q('mag_sceau_reforge', 'mag_ardoise', 'p', ap('sigil_of_rebirth', 4), ('Sceaux de renaissance', 'Sigils of Rebirth'),
      ("Le carburant de la table de recréation : ardoise gemmée et poussière.",
       "Fuel for the reforging table: gem-fused slate and dust.")),
    q('mag_taille', 'mag_gemme', 'n', ap('gem_cutting_table'), ('La taille des gemmes', 'Gem Cutting Table'),
      ("Pierre lisse, cisailles, planches et poussière. Deux gemmes de même rareté, de la poussière et des matériaux en font une meilleure.",
       "Smooth stone, shears, planks and dust. Two gems of equal rarity, plus dust and materials, make a better one.")),
    q('mag_sceau_chasse', 'mag_ardoise', 'p', ap('sigil_of_socketing', 2), ('Sceaux de sertissage', 'Sigils of Socketing'),
      ("Souffle de dragon, améthyste, ardoise gemmée et poussière : ils ajoutent un emplacement à un objet.",
       "Dragon's breath, amethyst, gem-fused slate and dust: they add a socket to an item.")),
    q('mag_reforge_haute', 'mag_reforge mag_sceau_reforge', 'g', ap('reforging_table'), ('La recréation', 'Reforging Table'),
      ("Netherite, Sables arcaniques, briques du Nether et table simple : les raretés les plus hautes deviennent accessibles.",
       "Netherite, Arcane Sands, nether bricks and the simple table: the highest rarities open up.")),
    q('mag_augment', 'mag_reforge_haute', 'g', ap('augmenting_table'), ("La table d'augmentation", 'Augmenting Table'),
      ("Étoile du Nether, Perles divines, table d'enchantement. Elle améliore ou relance **un seul** affixe sans toucher aux autres.",
       "Nether star, Godforged Pearls, enchanting table. It upgrades or rerolls **a single** affix, leaving the rest.")),
    q('mag_spawner', 'mag_boss', 'p', adv('apotheosis:spawner/modifier'), ('Dompter un spawner', 'Tame a Spawner'),
      ("Les générateurs se modifient avec des objets : une montre raccourcit le délai, de la laine les rend muets. L'enchantement Toucher de soie permet de les ramasser.",
       "Spawners are tuned with items: a clock shortens the delay, wool silences them. Silk Touch picks them up."),
      icon='minecraft:spawner'),
]
GRID_GEMMES = '''
. . taille
. gemme
affixe . gpoussiere recycleur materiaux
. boss spawner . reforge reforge_haute augment
. . . ardoise sceau_reforge
. . . . sceau_chasse
'''

# ---------------------------------------------------------------- Alchimie
ALCHIMIE = [
    q('mag_alambic', '', 'n', mc('brewing_stand'), ("L'alambic", 'Brewing Stand'),
      ("Un bâton de blaze et de la pierre. La poudre de blaze l'alimente : tout commence au Nether.",
       "A blaze rod and cobblestone. Blaze powder fuels it: it all starts in the Nether.")),
    q('mag_verrue', 'mag_alambic', 'p', mc('nether_wart', 16), ('La verrue du Nether', 'Nether Wart'),
      ("Dans les forteresses. Plante-la sur du sable des âmes : elle donne la **potion étrange**, base de presque tout.",
       "Found in fortresses. Grow it on soul sand: it makes the **awkward potion**, base of nearly everything.")),
    q('mag_brassage', 'mag_verrue', 'n', adv('minecraft:nether/brew_potion'), ('Premier brassage', 'First Potion'),
      ("Fioles d'eau, puis verrue, puis un ingrédient d'effet. Sors une potion de l'alambic.",
       "Water bottles, then wart, then an effect ingredient. Take a potion from the stand."),
      icon='minecraft:potion'),
    q('mag_melon', 'mag_brassage', 'p', mc('glistering_melon_slice', 4), ('Le melon scintillant', 'Glistering Melon'),
      ("Melon et pépite d'or : la potion de **soin**.",
       "Melon and gold nuggets: the potion of **healing**.")),
    q('mag_carotte', 'mag_brassage', 'p', mc('golden_carrot', 4), ('La carotte dorée', 'Golden Carrot'),
      ("La **vision nocturne**, à emporter dans les mines et sous l'eau.",
       "**Night vision**, to take into mines and underwater.")),
    q('mag_magma', 'mag_brassage', 'p', mc('magma_cream', 4), ('La crème de magma', 'Magma Cream'),
      ("Poudre de blaze et boule de slime : la **résistance au feu**, ta meilleure amie au Nether.",
       "Blaze powder and a slimeball: **fire resistance**, your best friend in the Nether.")),
    q('mag_larme', 'mag_brassage', 'p', mc('ghast_tear', 2), ('La larme de Ghast', 'Ghast Tear'),
      ("La potion de **régénération**. Il faut la mériter : renvoie ses boules de feu.",
       "The potion of **regeneration**. Earn it: bat the fireballs back.")),
    q('mag_oeil', 'mag_brassage', 'p', mc('fermented_spider_eye', 2), ("L'œil fermenté", 'Fermented Eye'),
      ("Œil d'araignée, champignon et sucre. Il **corrompt** une potion : soin en dégâts, vitesse en lenteur.",
       "Spider eye, mushroom and sugar. It **corrupts** a potion: healing to harm, speed to slowness.")),
    q('mag_jet', 'mag_oeil', 'p', mc('splash_potion', 4), ('Les potions jetables', 'Splash Potions'),
      ("De la poudre à canon rend une potion **jetable**, sur toi ou sur l'ennemi.",
       "Gunpowder makes a potion **splash**, on you or on your foes.")),
    q('mag_dragon_souffle', 'mag_jet', 'n', mc('dragon_breath', 3), ('Le souffle du dragon', "Dragon's Breath"),
      ("Recueille à la bouteille les nuages du Dragon de l'End.",
       "Bottle the Ender Dragon's lingering clouds.")),
    q('mag_persistante', 'mag_dragon_souffle', 'p', mc('lingering_potion', 2), ('Les potions de zone', 'Lingering Potions'),
      ("Une potion jetable plus le souffle : elle laisse un nuage, et trempe des flèches à effet.",
       "A splash potion plus breath: it leaves a cloud and can tip arrows.")),
    q('mag_toutes', 'mag_larme mag_magma', 'g', adv('minecraft:nether/all_potions'), ("La pharmacie", 'A Furious Cocktail'),
      ("Porte tous les effets de potion du jeu de base **en même temps**. Prépare tout avant, et bois vite.",
       "Have every vanilla potion effect **at once**. Prepare everything first, and drink fast."),
      icon='minecraft:potion'),
    q('mag_patte', 'mag_larme', 'p', ap('lucky_foot'), ('Le pied chanceux', 'Lucky Foot'),
      ("Lâchée rarement par les lapins. Avec une potion étrange, elle donne la **Chance** (Apotheosis ajoute aussi Hâte et Résistance).",
       "Rarely dropped by rabbits. With an awkward potion it brews **Luck** (Apotheosis also adds Haste and Resistance).")),
    q('mag_charme', 'mag_patte', 'g', ap('potion_charm'), ('Le charme de potion', 'Potion Charm'),
      ("Trois potions identiques et de la poudre de blaze : un charme qui distribue l'effet à la demande, bien plus longtemps. Il se porte en accessoire.",
       "Three identical potions and blaze powder: a charm that gives the effect on demand, far longer. It can be worn.")),
]
GRID_ALCHIMIE = '''
. . . melon
. . . carotte
. . . magma toutes charme
alambic verrue brassage larme patte
. . . oeil jet dragon_souffle persistante
'''

# ---------------------------------------------------------------- Artefacts
ARTEFACTS = [
    q('mag_artefact', '', 'n', adv('artifacts:amateur_archaeologist'), ('Premier artefact', 'First Artifact'),
      ("Des objets oubliés des Skyzer : campements enfouis, coffres de structures, créatures qui les portent. Trouves-en un et porte-le.",
       "Forgotten Skyzer relics: buried campsites, structure chests, creatures wearing them. Find one and wear it."),
      icon='artifacts:superstitious_hat'),
    q('mag_mimic', 'mag_artefact', 'p', ('kill', 'artifacts:mimic', 1), ('La mimique', 'The Mimic'),
      ("Certains coffres des campements sont des **mimiques**. Abats-en un : il rend un artefact.",
       "Some campsite chests are **mimics**. Kill one: it gives up an artifact."),
      icon='artifacts:digging_claws'),
    q('mag_boeuf', 'mag_artefact', 'p', af('everlasting_beef'), ('Le bœuf éternel', 'Everlasting Beef'),
      ("Rarement sur une vache. Il se mange sans jamais disparaître.",
       "Rarely dropped by cows. Eat it and it never runs out.")),
    q('mag_steak', 'mag_boeuf', 'p', af('eternal_steak'), ('Le steak éternel', 'Eternal Steak'),
      ("Cuis le bœuf éternel au four, au fumoir ou au feu de camp. Fini la faim.",
       "Cook the everlasting beef in a furnace, smoker or campfire. Hunger is over.")),
    q('mag_parapluie', 'mag_artefact', 'p', af('umbrella'), ('Le parapluie', 'Umbrella'),
      ("Tenu en main, il ralentit la chute, et sert même de bouclier.",
       "Held in hand, it slows your fall and even works as a shield.")),
    q('mag_bouteille', 'mag_parapluie', 'p', af('cloud_in_a_bottle'), ('Nuage en bouteille', 'Cloud in a Bottle'),
      ("Porté en accessoire, il offre un double saut.",
       "Worn as an accessory, it grants a double jump.")),
    q('mag_flamant', 'mag_bouteille', 'n', af('helium_flamingo'), ("Le flamant d'hélium", 'Helium Flamingo'),
      ("Nager dans les airs pendant un court moment. Ridicule, et redoutablement utile.",
       "Swim through the air for a short while. Silly, and terribly useful.")),
    q('mag_masque', 'mag_mimic', 'p', af('snorkel'), ('Le tuba', 'Snorkel'),
      ("Respirer sous l'eau, le temps d'explorer les ruines englouties.",
       "Breathe underwater long enough to explore sunken ruins.")),
    q('mag_lunettes_nuit', 'mag_mimic', 'p', af('night_vision_goggles'), ('Vision nocturne', 'Night Goggles'),
      ("Voir dans le noir sans torche ni potion.",
       "See in the dark without torches or potions.")),
    q('mag_coeur_cristal', 'mag_mimic', 'p', af('crystal_heart'), ('Le cœur de cristal', 'Crystal Heart'),
      ("Des cœurs de vie en plus. Cherche-le dans les bastions et les cités de l'End.",
       "Extra hearts. Look in bastions and End cities.")),
    q('mag_gant', 'mag_mimic', 'p', af('power_glove'), ('Le gant de puissance', 'Power Glove'),
      ("Tes coups font plus mal.",
       "Your hits hurt more.")),
    q('mag_echarpe', 'mag_steak', 'p', af('lucky_scarf'), ("L'écharpe chanceuse", 'Lucky Scarf'),
      ("Un niveau de **Fortune** en plus sur tout ce que tu mines.",
       "One extra level of **Fortune** on everything you mine.")),
    q('mag_rechaud', 'mag_masque', 'p', af('pickaxe_heater'), ('Le chauffe-pioche', 'Pickaxe Heater'),
      ("Les minerais minés sortent déjà fondus.",
       "Mined ores come out already smelted.")),
    q('mag_griffes', 'mag_lunettes_nuit', 'p', af('digging_claws'), ('Les griffes fouisseuses', 'Digging Claws'),
      ("Elles accélèrent le minage et relèvent ton niveau de récolte à main nue.",
       "They speed up mining and raise your base mining level.")),
    q('mag_chaussures', 'mag_parapluie', 'p', [af('running_shoes'), af('bunny_hoppers')], ('Pieds légers', 'Light Feet'),
      ("Chaussures de course pour sprinter plus vite, chaussons lapin pour sauter haut sans dégâts de chute.",
       "Running shoes to sprint faster, bunny hoppers to jump high without fall damage.")),
]
GRID_ARTEFACTS = '''
. boeuf steak echarpe
. parapluie bouteille flamant
artefact . chaussures
. mimic masque rechaud
. . lunettes_nuit griffes
. . coeur_cristal
. . gant
'''

CHAPTERS = [
    chapter('magie_petales', 1, 'botania:white_mystical_flower', ('Botania : les fleurs', 'Botania: Flowers'),
            ('Pétales, apothicaire et premières matières vivantes.', 'Petals, apothecary and the first living materials.'),
            FLEURS, GRID_FLEURS, 'mag_', group='magie'),
    chapter('magie_mana', 2, 'botania:mana_pool', ('Botania : le mana', 'Botania: Mana'),
            ('Produire, stocker et infuser.', 'Produce, store and infuse.'), MANA, GRID_MANA, 'mag_', group='magie'),
    chapter('magie_runes', 3, 'botania:runic_altar', ('Botania : les runes', 'Botania: Runes'),
            ('Graver les runes et nourrir de plus grandes fleurs.', 'Carve runes and grow greater flowers.'),
            RUNES, GRID_RUNES, 'mag_', group='magie'),
    chapter('magie_flore', 4, 'botania:hopperhock', ('Botania : la flore', 'Botania: Working Flora'),
            ('Des fleurs qui travaillent pour toi.', 'Flowers that work for you.'), FLORE, GRID_FLORE, 'mag_', group='magie'),
    chapter('magie_bibelots', 5, 'botania:dirt_rod', ('Botania : les objets', 'Botania: Trinkets'),
            ('Bâtons, anneaux et pendentifs.', 'Rods, rings and pendants.'), OBJETS, GRID_OBJETS, 'mag_', group='magie'),
    chapter('magie_alfheim', 6, 'botania:terrasteel_ingot', ("Botania : Alfheim", 'Botania: Alfheim'),
            ('Le terracier et le commerce avec les Elfes.', 'Terrasteel and trade with the Elves.'),
            ALFHEIM, GRID_ALFHEIM, 'mag_', group='magie'),
    chapter('magie_gaia', 7, 'botania:gaia_ingot', ('Botania : Gaïa', 'Botania: Gaia'),
            ("L'Ender, le Gardien et les reliques.", 'Ender, the Guardian and great works.'),
            GAIA, GRID_GAIA, 'mag_', group='magie'),
    chapter('magie_arcanes', 8, 'ebwizardry:wand_novice', ("Sorcellerie : l'apprenti", 'Wizardry: Apprentice'),
            ('Cristaux, baguettes et premiers sorts.', 'Crystals, wands and first spells.'),
            ARCANES, GRID_ARCANES, 'mag_', group='magie'),
    chapter('magie_grimoire', 9, 'ebwizardry:wand_master', ('Sorcellerie : le maître', 'Wizardry: Mastery'),
            ('Éléments, ruines et baguettes de maître.', 'Elements, ruins and master wands.'),
            GRIMOIRE, GRID_GRIMOIRE, 'mag_', group='magie'),
    chapter('magie_enchant', 10, 'minecraft:enchanting_table', ("L'enchantement", 'Enchanting'),
            ('De la table aux bibliothèques de l’End.', 'From the table to End shelves.'),
            ENCHANT, GRID_ENCHANT, 'mag_', group='magie'),
    chapter('magie_gemmes', 11, 'apotheosis:gem', ('Gemmes et affixes', 'Gems and Affixes'),
            ('Récupérer, recréer, sertir.', 'Salvage, reforge, socket.'), GEMMES, GRID_GEMMES, 'mag_', group='magie'),
    chapter('magie_alchimie', 12, 'minecraft:brewing_stand', ("L'alchimie", 'Alchemy'),
            ('Brasser, corrompre, porter ses effets.', 'Brew, corrupt, carry your effects.'),
            ALCHIMIE, GRID_ALCHIMIE, 'mag_', group='magie'),
    chapter('magie_artefacts', 13, 'artifacts:umbrella', ('Les artefacts', 'Artifacts'),
            ('Les reliques oubliées des Skyzer.', 'Forgotten Skyzer relics.'), ARTEFACTS, GRID_ARTEFACTS, 'mag_', group='magie'),
]
