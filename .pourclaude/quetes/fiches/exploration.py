from fiche import chapter, quest


def q(qid, after, tier, goals, *args, **kw):
    """Comme fiche.quest ; un objet donné seul vaut « en posséder 1 » (le contrôle exige le nombre)."""
    if isinstance(goals, str):
        goals = ('item', goals, 1)
    return quest(qid, after, tier, goals, *args, **kw)


# Objets qui ne viennent d'aucune recette lue par le contrôle.
SOURCES = [
    # ramassés dans la nature, même si des machines savent aussi les produire
    'minecraft:oak_log', 'minecraft:oak_sapling', 'minecraft:crimson_stem', 'minecraft:warped_stem',
    # coffres du temple des abysses ; minerai de glace de la Lune et de Mars
    'deeperdarker:sculk_transmitter', 'ad_astra:ice_shard',
    # recette écrite avec des tags sans « minecraft: », que le contrôle ne lit pas
    'naturescompass:naturescompass',
    # butin de créatures : Araignée-Phalène, Rôdeurs, fragments d'antenne (ArPhEx) ; Warden (Deeper and Darker)
    'arphex:abyssal_shard', 'arphex:antenna', 'arphex:tectonic_tunneler', 'deeperdarker:heart_of_the_deep',
    # blocs-fossiles, gisements de goudron et permafrost (Fossils & Archeology)
    'fossil:fossil_bio', 'fossil:fossil_plant', 'fossil:relic_scrap', 'fossil:tar_drop', 'fossil:frozen_meat',
    'fossil:scarab_gem', 'fossil:stone_tablet', 'fossil:broken_sword', 'fossil:ancient_helmet', 'fossil:ancient_key',
    # sorties de l'analyseur et de la cuve (formats de recette du mod)
    'fossil:triceratops_dna', 'fossil:egg_item_triceratops', 'fossil:ancient_sword',
    # minerais des planètes (Ad Astra)
    'ad_astra:raw_desh', 'ad_astra:raw_ostrum', 'ad_astra:raw_calorite', 'ad_astra:cheese',
    # Ad Astra : haut-fourneau, compresseur, établi NASA et raffinerie (sorties notées « id », non lues)
    'ad_astra:steel_ingot', 'ad_astra:iron_plate', 'ad_astra:steel_plate', 'ad_astra:desh_plate',
    'ad_astra:ostrum_plate', 'ad_astra:calorite_plate', 'ad_astra:tier_1_rocket', 'ad_astra:tier_2_rocket',
    'ad_astra:tier_3_rocket', 'ad_astra:tier_4_rocket', 'ad_astra:oil_bucket', 'ad_astra:fuel_bucket',
    # pierre de l'Otherside et bois des biomes
    'deeperdarker:echo_log',
    'biomesoplenty:fir_log', 'biomesoplenty:willow_log', 'biomesoplenty:magic_log', 'biomesoplenty:redwood_log',
    'biomesoplenty:mahogany_log', 'biomesoplenty:jacaranda_log', 'biomesoplenty:palm_log',
    'biomesoplenty:dead_log', 'biomesoplenty:umbran_log', 'biomesoplenty:hellbark_log', 'biomesoplenty:maple_log',
    'biomeswevegone:aspen_log', 'biomeswevegone:baobab_log', 'biomeswevegone:cika_log',
    'biomeswevegone:cypress_log', 'biomeswevegone:ebony_log', 'biomeswevegone:holly_log',
    'biomeswevegone:ironwood_log', 'biomeswevegone:palo_verde_log', 'biomeswevegone:rainbow_eucalyptus_log',
    'biomeswevegone:sakura_log', 'biomeswevegone:skyris_log', 'biomeswevegone:white_mangrove_log',
    'biomeswevegone:witch_hazel_log', 'biomeswevegone:zelkova_log', 'biomeswevegone:blue_enchanted_log',
]


def it(name, n=1):
    return ('item', name, n)


def mc(name):
    return 'minecraft:' + name


def bop(name):
    return 'biomesoplenty:' + name


def bwg(name):
    return 'biomeswevegone:' + name


def aa(name):
    return 'ad_astra:' + name


def fo(name):
    return 'fossil:' + name


def biome(name):
    return ('biome', name)


def lieu(name):
    return ('structure', name)


def km(stat, n):
    return ('stat', f'minecraft:{stat}_one_cm', n * 100000)


def visite(dimension):
    return ('dimension', dimension)


# --- 1. Le voyageur ---------------------------------------------------------------------------------------------

DEPART = [
    q('exp_depart', '', 'p', ('check',), ('Le voyageur', 'The Wayfarer'),
      ("Avant les Comptoirs, les Skyzer marchaient. Ce livre suit leurs pas : routes, biomes, ruines, mondes lointains. Choisis par où commencer.",
       "Before the Trading Posts, the Skyzer walked. This book follows their steps: roads, biomes, ruins, far worlds. Pick where to start."),
      icon=mc('compass')),
    q('exp_marche1', 'exp_depart', 'p', km('walk', 1), ('Premiers pas', 'First Steps'),
      ("Marche **1 km**. Prends de la nourriture et de l'eau : avec Tough As Nails, la soif compte autant que la faim.",
       "Walk **1 km**. Bring food and water: with Tough As Nails, thirst matters as much as hunger."),
      icon=mc('leather_boots')),
    q('exp_course', 'exp_marche1', 'p', km('sprint', 5), ('Au pas de course', 'On the Run'),
      ("Sprinte sur **5 km**. Courir coûte plus de faim : garde des vivres.",
       "Sprint **5 km**. Running costs more hunger: keep supplies."),
      icon=mc('bread')),
    q('exp_marche25', 'exp_course', 'n', km('walk', 25), ('Le grand marcheur', 'Long Walker'),
      ("**25 km** à pied. Tu dois déjà avoir vu plus de pays que la plupart des colons.",
       "**25 km** on foot. By now you have seen more land than most settlers."),
      icon=mc('iron_boots')),
    q('exp_boussole', 'exp_depart', 'p', mc('compass'), ('La boussole', 'Compass'),
      ("Quatre lingots de fer autour d'une redstone. Elle montre le point d'apparition du monde : ton premier repère.",
       "Four iron ingots around redstone. It points to the world spawn: your first landmark.")),
    q('exp_carte', 'exp_boussole', 'p', mc('map'), ('La carte', 'Map'),
      ("Du papier autour d'une boussole. Ouvre-la pour la tracer ; une table de cartographie permet de l'agrandir.",
       "Paper around a compass. Open it to fill it; a cartography table zooms it out.")),
    q('exp_longuevue', 'exp_carte', 'p', mc('spyglass'), ('La longue-vue', 'Spyglass'),
      ("Des éclats d'améthyste et du cuivre. Repère tours et navires sans t'en approcher.",
       "Amethyst shards and copper. Spot towers and ships without getting close.")),
    q('exp_nature', 'exp_boussole', 'g', 'naturescompass:naturescompass', ("Boussole de la Nature", "Nature's Compass"),
      ("Une boussole, des bûches et des pousses. Clic droit pour **choisir un biome** et obtenir sa direction : elle guidera toutes les quêtes de biomes.",
       "A compass, logs and saplings. Right-click to **pick a biome** and get its direction: it will guide every biome quest.")),
    q('exp_stele', 'exp_depart', 'p', lieu(mc('village_plains')), ('Le premier village', 'First Village'),
      ("Commence par un village de plaine. Beaucoup de villages abritent une **stèle de voyage** (waystone).",
       "Start with a plains village. Many villages hold a **waystone**."),
      icon=mc('bell')),
    q('exp_pierre', 'exp_stele', 'p', 'waystones:warp_stone', ('La pierre de voyage', 'Warp Stone'),
      ("Émeraudes, perle de l'Ender et éclat d'améthyste. Elle te ramène à une stèle déjà activée, sans expérience, avec 30 s de recharge.",
       "Emeralds, an ender pearl and an amethyst shard. It warps you to an activated waystone, no experience, 30 s cooldown.")),
    q('exp_waystone', 'exp_pierre', 'g', ('place', 'waystones:waystone', 2), ('Mes propres stèles', 'My Own Waystones'),
      ("Pierre de voyage, obsidienne et briques de pierre. Pose-en **deux** : le voyage entre stèles est gratuit ; changer de dimension coûte 3 niveaux.",
       "Warp stone, obsidian and stone bricks. Place **two**: travel between them is free; changing dimension costs 3 levels."),
      icon='waystones:waystone'),
    q('exp_retour', 'exp_pierre', 'p', it('waystones:return_scroll', 3), ('Les parchemins', 'Return Scrolls'),
      ("Papier, pépites d'or et teinture violette. Un parchemin de retour à usage unique : glisses-en toujours un dans ton sac.",
       "Paper, gold nuggets and purple dye. A single-use return scroll: always keep one in your bag.")),
]

GRID_DEPART = '''
.      marche1  course  marche25
.      boussole carte   longuevue
depart .        nature  .
.      stele    pierre  waystone
.      .        .       retour
'''

# --- 2. Les montures et véhicules -------------------------------------------------------------------------------

VOIES = [
    q('exp_voies', '', 'p', ('check',), ('Les voies', 'The Ways'),
      ("Eau, rail, selle ou ciel : chaque route a sa monture. Le jeu compte la distance parcourue sur chacune.",
       "Water, rail, saddle or sky: every road has its mount. The game counts the distance on each."),
      icon=mc('oak_boat')),
    q('exp_bateau', 'exp_voies', 'p', mc('oak_boat'), ('La barque', 'Boat'),
      ("Cinq planches. Le moyen le plus rapide de traverser un océan en début de partie.",
       "Five planks. The fastest way across an ocean early on.")),
    q('exp_bateau5', 'exp_bateau', 'p', km('boat', 5), ('Cabotage', 'Coasting'),
      ("Rame sur **5 km**. Longe les côtes : phares, épaves et ports s'y cachent.",
       "Row **5 km**. Follow the coast: lighthouses, wrecks and ships hide there."),
      icon=mc('oak_boat')),
    q('exp_nage', 'exp_bateau5', 'p', km('swim', 2), ('Le nageur', 'Swimmer'),
      ("Nage **2 km** en sprintant dans l'eau. Surveille ton air avant de plonger vers les épaves.",
       "Swim **2 km** by sprinting in water. Watch your air before diving to wrecks."),
      icon=mc('turtle_helmet')),
    q('exp_wagonnet', 'exp_voies', 'p', [it(mc('minecart')), it(mc('rail'), 32)], ('Les rails', 'Rails'),
      ("Cinq lingots de fer pour le wagonnet ; fer et bâton pour les rails. La voie des premiers marchands.",
       "Five iron ingots for the cart; iron and a stick for rails. The first merchants' road.")),
    q('exp_rail2', 'exp_wagonnet', 'p', km('minecart', 2), ('La ligne', 'The Line'),
      ("Roule **2 km** en wagonnet. Des rails de propulsion alimentés évitent de pousser.",
       "Ride **2 km** in a minecart. Powered rails spare you the pushing."),
      icon=mc('powered_rail')),
    q('exp_selle', 'exp_voies', 'n', mc('saddle'), ('La selle', 'Saddle'),
      ("Elle ne se fabrique pas : cherche les coffres des donjons, temples et villages. Puis apprivoise un cheval en montant dessus.",
       "It cannot be crafted: search dungeon, temple and village chests. Then tame a horse by mounting it.")),
    q('exp_cheval', 'exp_selle', 'n', km('horse', 10), ('Le cavalier', 'Rider'),
      ("**10 km** à cheval. Idéal pour couvrir les plaines et les savanes.",
       "**10 km** on horseback. Ideal for plains and savannas."),
      icon=mc('golden_horse_armor')),
    q('exp_cochon', 'exp_cheval', 'p', km('pig', 1), ('Sur le dos du porc', 'Pig Express'),
      ("Une selle et une carotte au bout d'une canne : **1 km** à dos de cochon. Lent, mais mémorable.",
       "A saddle and a carrot on a stick: **1 km** on a pig. Slow but memorable."),
      icon=mc('carrot_on_a_stick')),
    q('exp_strider', 'exp_cheval', 'n', km('strider', 2), ("L'arpenteur de lave", 'Strider'),
      ("Dans le Nether, selle un strider et guide-le avec un champignon biscornu au bout d'une canne : **2 km** sur la lave.",
       "In the Nether, saddle a strider and steer it with a warped fungus on a stick: **2 km** over lava."),
      icon=mc('warped_fungus_on_a_stick')),
    q('exp_grimpe', 'exp_voies', 'p', ('stat', 'minecraft:climb_one_cm', 50000), ("L'alpiniste", 'Climber'),
      ("Grimpe **500 m** cumulés sur des échelles ou des lianes : mines et tours vont t'y aider.",
       "Climb **500 m** in total on ladders or vines: mines and towers will help."),
      icon=mc('ladder')),
    q('exp_chute', 'exp_grimpe', 'p', ('stat', 'minecraft:fall_one_cm', 100000), ('Le saut de la foi', 'Leap of Faith'),
      ("**1 km** de chute cumulée. Atterris dans l'eau : un seau plein vaut toutes les armures.",
       "**1 km** of total falling. Land in water: a full bucket beats any armour."),
      icon=mc('water_bucket')),
    q('exp_ailes', 'exp_voies', 'g', mc('elytra'), ('Les ailes', 'Elytra'),
      ("Dans les **navires de l'End**, au large des cités. Il faut d'abord trouver une forteresse et passer le portail.",
       "Found in **End ships** beside end cities. First you need a stronghold and the portal.")),
    q('exp_vol', 'exp_ailes', 'f', km('aviate', 50), ('Maître du ciel', 'Sky Master'),
      ("**50 km** en élytres, relancé par des feux d'artifice. Le monde n'a plus de frontières.",
       "**50 km** gliding, boosted by fireworks. The world has no borders left."),
      icon=mc('firework_rocket')),
]

GRID_VOIES = '''
.     bateau    bateau5  nage
.     wagonnet  rail2    .
voies selle     cheval   cochon
.     .         .        strider
.     grimpe    chute    .
.     ailes     vol      .
'''

# --- 3. Les terres connues --------------------------------------------------------------------------------------

TERRES = [
    q('exp_terres', '', 'p', ('check',), ('Les terres connues', 'Known Lands'),
      ("Les biomes du vieux monde. La Boussole de la Nature les désigne ; chacun garde ses ressources.",
       "The biomes of the old world. The Nature's Compass points to them; each keeps its resources."),
      icon=mc('grass_block')),
    q('exp_foret', 'exp_terres', 'p', [biome(mc('dark_forest')), it(mc('dark_oak_log'), 16)], ('La forêt sombre', 'Dark Forest'),
      ("Chêne noir et champignons géants. Sous la canopée, les monstres apparaissent même le jour.",
       "Dark oak and huge mushrooms. Under the canopy monsters spawn even in daytime."),
      icon=mc('dark_oak_log')),
    q('exp_cerisier', 'exp_foret', 'p', [biome(mc('cherry_grove')), it(mc('cherry_log'), 16)], ('Les cerisiers', 'Cherry Grove'),
      ("Sur les hauteurs, des arbres roses. Un bois de choix pour bâtir.",
       "Pink trees on high ground. A fine building wood."),
      icon=mc('cherry_sapling')),
    q('exp_mangrove', 'exp_cerisier', 'p', [biome(mc('mangrove_swamp')), it(mc('mangrove_log'), 16)], ('La mangrove', 'Mangrove Swamp'),
      ("Racines, boue et grenouilles. Les Skyzer y cachaient leurs caches.",
       "Roots, mud and frogs. The Skyzer hid their caches there."),
      icon=mc('mangrove_propagule')),
    q('exp_jungle', 'exp_terres', 'n', [biome(mc('jungle')), it(mc('cocoa_beans'), 8)], ('La jungle', 'Jungle'),
      ("Cacao, melons, temples. Garde un cap : on s'y perd vite.",
       "Cocoa, melons, temples. Keep a bearing: it is easy to get lost."),
      icon=mc('jungle_log')),
    q('exp_bambou', 'exp_jungle', 'p', [biome(mc('bamboo_jungle')), it(mc('bamboo'), 32)], ('La bambouseraie', 'Bamboo Jungle'),
      ("Le bambou sert d'échafaudage, de combustible et de bois. Des pandas y vivent.",
       "Bamboo makes scaffolding, fuel and planks. Pandas live there."),
      icon=mc('bamboo')),
    q('exp_champignon', 'exp_bambou', 'n', biome(mc('mushroom_fields')), ("L'île aux champignons", 'Mushroom Fields'),
      ("Une île perdue en océan, sans monstres. Très rare : la boussole est indispensable.",
       "A lone ocean island, free of monsters. Very rare: you need the compass."),
      icon=mc('red_mushroom_block')),
    q('exp_desert', 'exp_terres', 'p', [biome(mc('desert')), it(mc('cactus'), 16)], ('Le désert', 'Desert'),
      ("Chaleur et soif : emporte de quoi boire. Pyramides et tombes s'y enfouissent.",
       "Heat and thirst: bring drinks. Pyramids and tombs lie there."),
      icon=mc('cactus')),
    q('exp_badlands', 'exp_desert', 'p', [biome(mc('badlands')), it(mc('red_sand'), 32)], ('Les badlands', 'Badlands'),
      ("Terre cuite colorée et mines à ciel ouvert : l'or y est plus fréquent.",
       "Coloured terracotta and exposed mineshafts: gold is more common."),
      icon=mc('terracotta')),
    q('exp_savane', 'exp_badlands', 'p', [biome(mc('savanna')), it(mc('acacia_log'), 16)], ('La savane', 'Savanna'),
      ("Acacias et chevaux : un bon endroit pour chercher une monture.",
       "Acacias and horses: a good place to find a mount."),
      icon=mc('acacia_log')),
    q('exp_neige', 'exp_terres', 'p', [biome(mc('snowy_plains')), it(mc('snowball'), 16)], ('Les plaines gelées', 'Snowy Plains'),
      ("Le froid mord : couvre-toi. Igloos et villages de neige y attendent.",
       "The cold bites: dress warm. Igloos and snow villages await."),
      icon=mc('snow_block')),
    q('exp_glace', 'exp_neige', 'p', [biome(mc('ice_spikes')), it(mc('packed_ice'), 16)], ('Les pics de glace', 'Ice Spikes'),
      ("La glace compactée se ramasse avec Toucher de soie. Elle nourrira un jour le carburant cryogénique.",
       "Packed ice needs Silk Touch. One day it will feed cryogenic fuel."),
      icon=mc('packed_ice')),
    q('exp_sommets', 'exp_glace', 'n', biome(mc('jagged_peaks')), ('Les cimes', 'Jagged Peaks'),
      ("Les plus hauts sommets : émeraudes dans la roche et chèvres sur les arêtes.",
       "The highest peaks: emeralds in the rock and goats on the ridges."),
      icon=mc('emerald')),
    q('exp_cavesluxe', 'exp_terres', 'p', [biome(mc('lush_caves')), it(mc('glow_berries'), 8)], ('Les grottes vives', 'Lush Caves'),
      ("Sous les azalées de surface : baies lumineuses et axolotls.",
       "Below surface azaleas: glow berries and axolotls."),
      icon=mc('glow_berries')),
    q('exp_stalactites', 'exp_cavesluxe', 'p', [biome(mc('dripstone_caves')), it(mc('pointed_dripstone'), 16)], ('Les concrétions', 'Dripstone Caves'),
      ("Stalactites et cuivre abondant. Sous un chaudron, la goutte de lave fait une source infinie.",
       "Stalactites and plenty of copper. Dripping lava into a cauldron gives endless lava."),
      icon=mc('pointed_dripstone')),
]

GRID_TERRES = '''
.      foret    cerisier    mangrove
.      jungle   bambou      champignon
terres desert   badlands    savane
.      neige    glace       sommets
.      cavesluxe stalactites .
'''

# --- 4. Biomes O' Plenty ----------------------------------------------------------------------------------------


def arbre(qid, after, tier, bio, bois, titre, texte, n=16):
    return q(qid, after, tier, [biome(bio), it(bois, n)], titre, texte, icon=bois)


ABONDANCE = [
    q('exp_bop', '', 'p', ('check',), ("Terres d'abondance", 'Lands of Plenty'),
      ("Biomes O' Plenty sème des paysages nouveaux. Visite chacun et rapporte son bois : les bâtisseurs des Comptoirs le réclament.",
       "Biomes O' Plenty scatters new landscapes. Visit each and bring back its wood: the Trading Post builders want it."),
      icon=bop('flowering_oak_sapling')),
    arbre('exp_sapins', 'exp_bop', 'p', bop('coniferous_forest'), bop('fir_log'), ('Les sapinières', 'Fir Forests'),
          ("Forêt de conifères : le **sapin** de Biomes O' Plenty.", "Coniferous forest: Biomes O' Plenty **fir**.")),
    arbre('exp_erables', 'exp_sapins', 'p', bop('maple_woods'), bop('maple_log'), ('Les érables', 'Maple Woods'),
          ("Un automne permanent d'**érables** rouges.", "An endless autumn of red **maple**.")),
    arbre('exp_sequoias', 'exp_erables', 'n', bop('redwood_forest'), bop('redwood_log'), ('Les séquoias', 'Redwoods'),
          ("Des géants qui donnent des piles de bois à chaque abattage.", "Giants that give stacks of wood per tree."), 32),
    arbre('exp_saules', 'exp_bop', 'p', bop('bayou'), bop('willow_log'), ('Le bayou', 'Bayou'),
          ("Marais de **saules**. Les huttes de sorcières y sont chez elles.", "A **willow** swamp. Witch huts feel at home here.")),
    arbre('exp_acajou', 'exp_saules', 'p', bop('rainforest'), bop('mahogany_log'), ('La forêt pluviale', 'Rainforest'),
          ("Lianes, humidité et **acajou**.", "Vines, humidity and **mahogany**.")),
    arbre('exp_mystique', 'exp_acajou', 'n', bop('mystic_grove'), bop('magic_log'), ('Le bosquet mystique', 'Mystic Grove'),
          ("Des arbres au bois **magique**, bleuté. La Sève y affleure, disent les anciens.", "Trees of bluish **magic wood**. The Sap surfaces here, elders say.")),
    arbre('exp_palmiers', 'exp_bop', 'p', bop('tropics'), bop('palm_log'), ('Les tropiques', 'Tropics'),
          ("Plages, **palmiers** et eau claire.", "Beaches, **palms** and clear water.")),
    arbre('exp_jacarandas', 'exp_palmiers', 'p', bop('jacaranda_glade'), bop('jacaranda_log'), ('Les jacarandas', 'Jacaranda Glade'),
          ("Une clairière aux fleurs mauves.", "A glade of mauve blossoms.")),
    q('exp_volcan', 'exp_jacarandas', 'p', [biome(bop('volcano')), it(mc('obsidian'), 8)], ('Le volcan', 'Volcano'),
      ("Lave en surface et roches noires. Approche avec un seau d'eau : tu repartiras avec de l'obsidienne.",
       "Surface lava and black rock. Bring a water bucket: leave with obsidian."),
      icon=mc('obsidian')),
    arbre('exp_mort', 'exp_bop', 'p', bop('dead_forest'), bop('dead_log'), ('La forêt morte', 'Dead Forest'),
          ("Troncs gris et silence. Le manoir des Evocateurs aime ces parages.", "Grey trunks and silence. Woodland mansions like these parts.")),
    arbre('exp_ombreux', 'exp_mort', 'p', bop('ominous_woods'), bop('umbran_log'), ('Le bois sinistre', 'Ominous Woods'),
          ("Le bois **ombreux** pousse sous un ciel lugubre : y entrer de nuit est une mauvaise idée.", "**Umbran** wood grows under a grim sky: do not enter at night.")),
    q('exp_toundra', 'exp_bop', 'p', biome(bop('tundra')), ('La toundra', 'Tundra'),
      ("Des buissons roux sur une terre froide : campements et villages de taïga s'y montrent.",
       "Rusty shrubs on cold ground: camps and taiga villages show up."),
      icon=mc('sweet_berries')),
    q('exp_lavande', 'exp_toundra', 'p', biome(bop('lavender_field')), ('Champs de lavande', 'Lavender Fields'),
      ("Une mer violette. Les plus beaux panoramas du continent.",
       "A sea of violet. The finest views on the continent."),
      icon=bop('wildflower')),
]

GRID_ABONDANCE = '''
.   sapins   erables    sequoias
.   saules   acajou     mystique
bop palmiers jacarandas volcan
.   mort     ombreux    .
.   toundra  lavande    .
'''

# --- 5. Biomes We've Gone ---------------------------------------------------------------------------------------

LOINTAINES = [
    q('exp_bwg', '', 'p', ('check',), ('Terres lointaines', 'Distant Lands'),
      ("« Oh The Biomes We've Gone » garde les paysages les plus étranges. Chacun offre un bois qu'on ne trouve nulle part ailleurs.",
       "\"Oh The Biomes We've Gone\" holds the strangest landscapes. Each offers a wood found nowhere else."),
      icon=bwg('sakura_log')),
    arbre('exp_sakura', 'exp_bwg', 'p', bwg('sakura_grove'), bwg('sakura_log'), ('Le bosquet sakura', 'Sakura Grove'),
          ("Cerisiers blancs et jaunes.", "White and yellow blossom trees.")),
    arbre('exp_zelkova', 'exp_sakura', 'p', bwg('zelkova_forest'), bwg('zelkova_log'), ('Les zelkovas', 'Zelkova Forest'),
          ("Des ormes rouges et leurs baies bleues.", "Red zelkovas and blue berries.")),
    arbre('exp_skyris', 'exp_zelkova', 'n', bwg('skyris_vale'), bwg('skyris_log'), ('La vallée Skyris', 'Skyris Vale'),
          ("La vallée qui porte le nom des Skyzer. Des **villages Skyris** s'y dressent.", "The vale named after the Skyzer. **Skyris villages** stand here.")),
    arbre('exp_cypres', 'exp_bwg', 'p', bwg('cypress_swamplands'), bwg('cypress_log'), ('Les cyprès', 'Cypress Swamp'),
          ("Marécages où poussent les **cyprès** et parfois un village lacustre.", "Swamps of **cypress**, sometimes with a swamp village.")),
    arbre('exp_mangroveblanche', 'exp_cypres', 'p', bwg('white_mangrove_marshes'), bwg('white_mangrove_log'), ('Mangrove blanche', 'White Mangrove'),
          ("Un marais pâle aux racines claires.", "A pale marsh with light roots.")),
    arbre('exp_sorciere', 'exp_mangroveblanche', 'p', bwg('weeping_witch_forest'), bwg('witch_hazel_log'), ('Forêt pleureuse', 'Weeping Forest'),
          ("L'**hamamélis** sous des champignons géants. Le village de Salem s'y cache.", "**Witch hazel** under huge mushrooms. The Salem village hides here.")),
    arbre('exp_baobab', 'exp_bwg', 'p', bwg('baobab_savanna'), bwg('baobab_log'), ('Les baobabs', 'Baobab Savanna'),
          ("Des troncs énormes : un seul arbre remplit ton sac.", "Huge trunks: one tree fills your bag."), 32),
    arbre('exp_paloverde', 'exp_baobab', 'p', bwg('atacama_outback'), bwg('palo_verde_log'), ("L'arrière-pays", 'Atacama Outback'),
          ("Désert rouge et **palo verde**. Bois rare, soif garantie.", "Red desert and **palo verde**. Rare wood, sure thirst.")),
    arbre('exp_boisdefer', 'exp_paloverde', 'n', bwg('ironwood_gour'), bwg('ironwood_log'), ('Le bois de fer', 'Ironwood Gour'),
          ("Des plateaux taillés par le vent, couverts de **bois de fer**.", "Wind-carved plateaus covered with **ironwood**.")),
    arbre('exp_houx', 'exp_bwg', 'p', bwg('dacite_ridges'), bwg('holly_log'), ('Les crêtes de dacite', 'Dacite Ridges'),
          ("Roche claire et **houx** à baies.", "Pale stone and berry **holly**.")),
    arbre('exp_ebene', 'exp_houx', 'p', bwg('ebony_woods'), bwg('ebony_log'), ("Les bois d'ébène", 'Ebony Woods'),
          ("L'**ébène**, un bois très sombre, sous des champignons géants.", "Very dark **ebony** wood, under huge mushrooms.")),
    arbre('exp_enchante', 'exp_ebene', 'g', bwg('enchanted_tangle'), bwg('blue_enchanted_log'), ('Fourré enchanté', 'Enchanted Tangle'),
          ("Bois **enchanté** bleu et vert. Le trophée du botaniste voyageur.", "Blue and green **enchanted wood**. The travelling botanist's prize.")),
    arbre('exp_arcenciel', 'exp_bwg', 'p', bwg('crag_gardens'), bwg('rainbow_eucalyptus_log'), ('Les jardins de roc', 'Crag Gardens'),
          ("L'**eucalyptus arc-en-ciel** pousse sur des pitons couverts de jungle.", "**Rainbow eucalyptus** grows on jungle-clad crags.")),
    q('exp_dragees', 'exp_arcenciel', 'p', [biome(bwg('dead_sea')), it(mc('sand'), 32)], ('La mer morte', 'Dead Sea'),
      ("Une mer salée aux arches de calcaire.", "A salt sea with dripstone arches."), icon=mc('pointed_dripstone')),
]

GRID_LOINTAINES = '''
.   sakura    zelkova         skyris
.   cypres    mangroveblanche sorciere
bwg baobab    paloverde       boisdefer
.   houx      ebene           enchante
.   arcenciel dragees         .
'''

# --- 6. Villages et haltes --------------------------------------------------------------------------------------

VILLAGES = [
    q('exp_halte', '', 'p', ('check',), ('Les haltes', 'Waystops'),
      ("Villages, tavernes, camps : là où souffler, commercer et remplir son sac avant les ruines.",
       "Villages, taverns, camps: places to rest, trade and restock before the ruins."),
      icon=mc('bell')),
    q('exp_vdesert', 'exp_halte', 'p', lieu(mc('village_desert')), ('Village du désert', 'Desert Village'),
      ("Maisons de grès au milieu du sable. Bois rare, mais les coffres aident.",
       "Sandstone houses amid the sand. Little wood, but chests help."),
      icon=mc('cut_sandstone')),
    q('exp_vsavane', 'exp_vdesert', 'p', lieu(mc('village_savanna')), ('Village de savane', 'Savanna Village'),
      ("Acacia et terre cuite. Les plus colorés des villages anciens.",
       "Acacia and terracotta. The most colourful of the old villages."),
      icon=mc('acacia_planks')),
    q('exp_vtaiga', 'exp_vsavane', 'p', lieu(mc('village_taiga')), ('Village de taïga', 'Taiga Village'),
      ("Sapins, fourneaux et baies. Parfait pour les provisions d'hiver.",
       "Spruce, furnaces and berries. Good for winter supplies."),
      icon=mc('spruce_planks')),
    q('exp_vneige', 'exp_vtaiga', 'p', lieu(mc('village_snowy')), ('Village des neiges', 'Snowy Village'),
      ("Le dernier des cinq grands villages.",
       "The last of the five great villages."),
      icon=mc('blue_ice')),
    q('exp_taverne', 'exp_halte', 'p', lieu('explorify:tavern'), ('La taverne', 'Tavern'),
      ("Une auberge de bord de route, dans les prairies et broussailles.",
       "A roadside inn in grasslands and shrublands."),
      icon=mc('barrel')),
    q('exp_ferme', 'exp_taverne', 'p', lieu('explorify:farmstead'), ('La métairie', 'Farmstead'),
      ("Fermes isolées des mêmes plaines : de quoi lancer tes cultures.",
       "Lonely farms on the same plains: a start for your crops."),
      icon=mc('hay_block')),
    q('exp_guet', 'exp_ferme', 'p', lieu('explorify:watchtower/plains'), ('La tour de guet', 'Watchtower'),
      ("Monte : la vue révèle ce que la plaine cachait.",
       "Climb up: the view reveals what the plains hid."),
      icon=mc('ladder')),
    q('exp_camp', 'exp_halte', 'p', lieu('explorify:campsite'), ('Le bivouac', 'Campsite'),
      ("Des tentes abandonnées dans la taïga et la toundra.",
       "Abandoned tents in taiga and tundra."),
      icon=mc('campfire')),
    q('exp_sanctuaire', 'exp_camp', 'p', lieu('explorify:desert_shrine'), ('Autel du désert', 'Desert Shrine'),
      ("Un petit sanctuaire ensablé, assez fréquent.",
       "A small buried shrine, fairly common."),
      icon=mc('chiseled_sandstone')),
    q('exp_mausolee', 'exp_sanctuaire', 'n', lieu('explorify:mausoleum'), ('Le mausolée', 'Mausoleum'),
      ("Tombeau des forêts : les morts y veillent.",
       "A forest tomb: the dead keep watch."),
      icon=mc('mossy_stone_bricks')),
    q('exp_marchands', 'exp_halte', 'p', lieu('dungeons_arise:merchant_campsite'), ('Camp de marchands', 'Merchant Camp'),
      ("Des marchands nomades dans les plaines et prairies. Ancêtres des Comptoirs.",
       "Nomad merchants on plains and meadows. Forerunners of the Trading Posts."),
      icon=mc('emerald')),
    q('exp_puits', 'exp_marchands', 'p', lieu('dungeons_arise:wishing_well'), ('Le puits aux vœux', 'Wishing Well'),
      ("Fais un vœu, puis regarde au fond.",
       "Make a wish, then look down."),
      icon=mc('water_bucket')),
    q('exp_bwgvillage', 'exp_puits', 'p', lieu('biomeswevegone:village/skyris'), ('Village Skyris', 'Skyris Village'),
      ("Dans la vallée Skyris : un village aux couleurs des anciens.",
       "In Skyris Vale: a village in the old colours."),
      icon=bwg('skyris_planks')),
    q('exp_salem', 'exp_bwgvillage', 'p', lieu('biomeswevegone:village/salem'), ('Le village de Salem', 'Salem Village'),
      ("Sous la forêt pleureuse, un village aux airs de conte de sorcières.",
       "Under the weeping forest, a village straight out of a witch tale."),
      icon=mc('cauldron')),
]

GRID_VILLAGES = '''
.     vdesert    vsavane    vtaiga   vneige   .
.     taverne    ferme      guet     .        .
halte camp       sanctuaire mausolee .        .
.     marchands  puits      bwgvillage salem  .
'''

# --- 7. La mer --------------------------------------------------------------------------------------------------

MER = [
    q('exp_mer', '', 'p', ('check',), ('Le grand large', 'The Open Sea'),
      ("Épaves, pirates et temples engloutis. Prends une barque, de l'air et de quoi respirer sous l'eau.",
       "Wrecks, pirates and drowned temples. Take a boat, air and something to breathe with."),
      icon=mc('spruce_boat')),
    q('exp_epave', 'exp_mer', 'p', lieu(mc('shipwreck')), ("L'épave", 'Shipwreck'),
      ("Les coffres d'épave gardent parfois une **carte au trésor**.",
       "Wreck chests sometimes hold a **treasure map**."),
      icon=mc('oak_chest_boat')),
    q('exp_tresor', 'exp_epave', 'n', [lieu(mc('buried_treasure')), it(mc('heart_of_the_sea'))], ('Le trésor enfoui', 'Buried Treasure'),
      ("Suis la carte d'une épave et creuse sous la croix : le **cœur de la mer** y dort.",
       "Follow a wreck map and dig under the cross: the **heart of the sea** lies there."),
      icon=mc('heart_of_the_sea')),
    q('exp_conduit', 'exp_tresor', 'p', mc('conduit'), ('Le conduit', 'Conduit'),
      ("Cœur de la mer et huit coquilles de nautile. Entouré de prismarine, il te laisse respirer et voir sous l'eau.",
       "Heart of the sea plus eight nautilus shells. Framed in prismarine, it lets you breathe and see underwater.")),
    q('exp_ruineocean', 'exp_mer', 'p', lieu(mc('ocean_ruin_warm')), ('Ruines chaudes', 'Warm Ruins'),
      ("Dans les mers tièdes, des maisons englouties à fouiller.",
       "In warm seas, sunken houses to search."),
      icon=mc('prismarine_shard')),
    q('exp_monument', 'exp_ruineocean', 'g', lieu(mc('monument')), ('Le monument marin', 'Ocean Monument'),
      ("Dans les océans profonds, gardé par des gardiens. Potions d'apnée et de vision nocturne recommandées.",
       "In deep oceans, watched by guardians. Bring water breathing and night vision."),
      icon=mc('prismarine')),
    q('exp_anciens', 'exp_monument', 'p', lieu('dungeons_enhanced:elders_temple'), ('Temple des Anciens', "Elders' Temple"),
      ("Un second temple des profondeurs, des mêmes océans.",
       "A second deep temple, in the same oceans."),
      icon=mc('sea_lantern')),
    q('exp_phare', 'exp_mer', 'p', lieu('dungeons_arise:lighthouse'), ('Le phare', 'Lighthouse'),
      ("Sur les plages : un repère visible de très loin.",
       "On the beaches: a landmark seen from afar."),
      icon=mc('lantern')),
    q('exp_pirates', 'exp_phare', 'p', lieu('dungeons_enhanced:pirate_ship'), ('Le navire pirate', 'Pirate Ship'),
      ("En pleine mer. L'équipage défend son butin.",
       "On the open sea. The crew defends its loot."),
      icon=mc('black_banner')),
    q('exp_hollandais', 'exp_pirates', 'n', lieu('dungeons_enhanced:flying_dutchman'), ('Le Hollandais volant', 'Flying Dutchman'),
      ("Le vaisseau fantôme, très rare. On dit qu'il se mérite.",
       "The ghost ship, very rare. It has to be earned."),
      icon=mc('soul_lantern')),
    q('exp_galere', 'exp_mer', 'p', lieu('dungeons_arise:illager_galley'), ('La galère', 'Illager Galley'),
      ("Un bâtiment de pillards en haute mer.",
       "A raider vessel on the high sea."),
      icon=mc('crossbow')),
    q('exp_typhon', 'exp_galere', 'n', lieu('dungeons_arise:typhon'), ('Le Typhon', 'Typhon'),
      ("Un autre navire des mers froides et profondes, à ne pas aborder sans préparation.",
       "Another ship of cold and deep seas; do not board unprepared."),
      icon=mc('trident')),
]

GRID_MER = '''
.   epave      tresor   conduit
.   ruineocean monument anciens
mer phare      pirates  hollandais
.   galere     typhon   .
'''

# --- 8. Donjons (Dungeons Enhanced) -----------------------------------------------------------------------------

DONJONS = [
    q('exp_donjons', '', 'p', ('check',), ('Les vieux donjons', 'Old Dungeons'),
      ("Des ruines éparpillées sur tout le continent. Épée, torches, nourriture : entre préparé.",
       "Ruins scattered across the continent. Sword, torches, food: go in ready."),
      icon=mc('iron_sword')),
    q('exp_ruinebat', 'exp_donjons', 'p', lieu('dungeons_enhanced:ruined_building'), ('Bâtiment en ruine', 'Ruined Building'),
      ("Un vestige courant des forêts et des plaines.", "A common remain of forests and plains."),
      icon=mc('cracked_stone_bricks')),
    q('exp_druides', 'exp_ruinebat', 'p', lieu('dungeons_enhanced:druid_circle'), ('Cercle druidique', 'Druid Circle'),
      ("Pierres levées dans les prairies et les vergers.", "Standing stones in meadows and orchards."),
      icon=mc('mossy_cobblestone')),
    q('exp_mazure', 'exp_druides', 'p', lieu('dungeons_enhanced:tall_witch_hut'), ('La haute mazure', 'Tall Witch Hut'),
      ("Une tour de sorcière dans les marais.", "A witch tower in the swamps."), icon=mc('brewing_stand')),
    q('exp_tourguet', 'exp_mazure', 'n', lieu('dungeons_enhanced:witch_tower'), ('Tour de sorcière', 'Witch Tower'),
      ("Rare, dans les forêts et les champs.", "Rare, in forests and fields."), icon=mc('glass_bottle')),
    q('exp_temple', 'exp_donjons', 'p', lieu('dungeons_enhanced:desert_temple'), ('Temple des sables', 'Sand Temple'),
      ("Dans les déserts. Méfie-toi des pièges sous tes pieds.", "In deserts. Beware of traps underfoot."),
      icon=mc('sandstone')),
    q('exp_tombe', 'exp_temple', 'p', lieu('dungeons_enhanced:desert_tomb'), ('La tombe', 'Desert Tomb'),
      ("Une sépulture du désert, plus fréquente que le temple.", "A desert grave, more common than the temple."),
      icon=mc('bone_block')),
    q('exp_glacepit', 'exp_tombe', 'p', lieu('dungeons_enhanced:ice_pit'), ('La fosse de glace', 'Ice Pit'),
      ("Dans les terres enneigées.", "In snowy lands."), icon=mc('ice')),
    q('exp_jonquille', 'exp_glacepit', 'p', lieu('dungeons_enhanced:jungle_monument'), ('Monument jungle', 'Jungle Monument'),
      ("Perdu sous les feuillages tropicaux.", "Lost under tropical foliage."), icon=mc('mossy_stone_bricks')),
    q('exp_crypte', 'exp_donjons', 'p', lieu('dungeons_enhanced:deep_crypt'), ('La crypte', 'Deep Crypt'),
      ("Sous presque tous les biomes : creuse.", "Below almost any biome: dig."), icon=mc('deepslate_bricks')),
    q('exp_mortstour', 'exp_crypte', 'p', lieu('dungeons_enhanced:tower_of_the_undead'), ('Tour des morts', 'Undead Tower'),
      ("Une tour de morts-vivants, possible presque partout.", "A tower of the undead, possible almost anywhere."),
      icon=mc('skeleton_skull')),
    q('exp_grandsous', 'exp_mortstour', 'n', lieu('dungeons_enhanced:large_dungeon'), ('Grand donjon', 'Large Dungeon'),
      ("Des étages de salles souterraines. Prévois plusieurs piles de torches.", "Floors of underground rooms. Bring several stacks of torches."),
      icon=mc('chain')),
    q('exp_chateau', 'exp_grandsous', 'g', lieu('dungeons_enhanced:castle'), ('Le château', 'The Castle'),
      ("Rare forteresse de surface. Le genre d'endroit où les Skyzer gardaient leurs registres.", "A rare surface fortress. Where the Skyzer kept their records."),
      icon=mc('stone_bricks')),
    q('exp_labyrinthe', 'exp_donjons', 'p', lieu('dungeons_enhanced:monster_maze'), ('Le dédale', 'Monster Maze'),
      ("Dans les forêts sombres et les séquoias.", "In dark and redwood forests."), icon=mc('cobweb')),
    q('exp_mineur', 'exp_labyrinthe', 'p', lieu('dungeons_enhanced:miners_house'), ('Maison du mineur', "Miner's House"),
      ("Dans les badlands, près des filons d'or.", "In badlands, near gold seams."), icon=mc('iron_pickaxe')),
    q('exp_camppillard', 'exp_mineur', 'p', lieu('dungeons_enhanced:pillager_camp'), ('Camp de pillards', 'Pillager Camp'),
      ("Un camp fortifié. La bannière signale un raid à venir.", "A fortified camp. The banner warns of a raid to come."),
      icon=mc('crossbow')),
]

GRID_DONJONS = '''
.       ruinebat   druides  mazure    tourguet
.       temple     tombe    glacepit  jonquille
donjons crypte     mortstour grandsous chateau
.       labyrinthe mineur   camppillard .
'''

# --- 9. Forteresses (Dungeons Arise) ----------------------------------------------------------------------------

FORTERESSES = [
    q('exp_forts', '', 'p', ('check',), ('Les forteresses', 'Great Strongholds'),
      ("Dungeons Arise bâtit des lieux immenses et rares, espacés d'environ un kilomètre. La longue-vue est ton amie.",
       "Dungeons Arise builds huge, rare places, spread about a kilometre apart. The spyglass is your friend."),
      icon=mc('spyglass')),
    q('exp_campillager', 'exp_forts', 'p', lieu('dungeons_arise:illager_campsite'), ('Campement illageois', 'Illager Camp'),
      ("Un campement d'illageois sur les plaines et les hautes terres.", "An illager camp on plains and highlands."), icon=mc('white_banner')),
    q('exp_moulin', 'exp_campillager', 'p', lieu('dungeons_arise:illager_windmill'), ('Le moulin noir', 'Illager Windmill'),
      ("Un moulin tenu par des pillards.", "A windmill held by raiders."), icon=mc('wheat')),
    q('exp_fortillager', 'exp_moulin', 'n', lieu('dungeons_arise:illager_fort'), ('Le fort illageois', 'Illager Fort'),
      ("Une garnison complète dans les forêts.", "A full garrison in the forests."), icon=mc('stone_brick_wall')),
    q('exp_taverneg', 'exp_forts', 'p', lieu('dungeons_arise:greenwood_pub'), ('La taverne verte', 'Greenwood Pub'),
      ("Une auberge perdue dans les bois. Pas toujours accueillante.", "An inn lost in the woods. Not always welcoming."), icon=mc('oak_log')),
    q('exp_ancientemple', 'exp_taverneg', 'p', lieu('dungeons_arise:abandoned_temple'), ('Temple abandonné', 'Abandoned Temple'),
      ("La nature a repris ses droits.", "Nature has taken it back."), icon=mc('vine')),
    q('exp_monastere', 'exp_ancientemple', 'n', lieu('dungeons_arise:monastery'), ('Le monastère', 'Monastery'),
      ("Des moines disparus ont laissé leurs salles.", "Vanished monks left their halls."), icon=mc('bookshelf')),
    q('exp_dirigeable', 'exp_forts', 'p', lieu('dungeons_arise:small_blimp'), ('Le dirigeable', 'Small Blimp'),
      ("Regarde en l'air : il flotte au-dessus des forêts et des plaines.", "Look up: it floats above forests and plains."), icon=mc('white_wool')),
    q('exp_nidmeca', 'exp_dirigeable', 'p', lieu('dungeons_arise:mechanical_nest'), ('Nid mécanique', 'Mechanical Nest'),
      ("Un repaire d'engrenages, vestige du Règne.", "A lair of cogs, relic of the Reign."), icon=mc('iron_block')),
    q('exp_fonderie', 'exp_nidmeca', 'n', lieu('dungeons_arise:foundry'), ('La fonderie', 'Foundry'),
      ("Des forges géantes : de quoi se croire chez les anciens.", "Giant forges: like stepping into the past."), icon=mc('blast_furnace')),
    q('exp_mines', 'exp_forts', 'p', lieu('dungeons_arise:mining_system'), ('Le réseau minier', 'Mining System'),
      ("Des galeries sans fin, sous la surface.", "Endless galleries below ground."), icon=mc('rail')),
    q('exp_brulees', 'exp_mines', 'p', lieu('dungeons_arise:scorched_mines'), ('Mines brûlées', 'Scorched Mines'),
      ("Dans les déserts.", "In deserts."), icon=mc('orange_terracotta')),
    q('exp_shiraz', 'exp_brulees', 'n', lieu('dungeons_arise:shiraz_palace'), ('Palais de Shiraz', 'Shiraz Palace'),
      ("Un palais du désert, l'une des plus belles découvertes.", "A desert palace, one of the finest finds."), icon=mc('gold_block')),
    q('exp_colisee', 'exp_forts', 'p', lieu('dungeons_arise:coliseum'), ('Le Colisée', 'Coliseum'),
      ("Une arène sur les plaines. Entre armé.", "An arena on the plains. Go in armed."), icon=mc('iron_axe')),
    q('exp_keepkayra', 'exp_colisee', 'p', lieu('dungeons_arise:keep_kayra'), ('Donjon de Kayra', 'Keep Kayra'),
      ("Dans les marais et mangroves.", "In swamps and mangroves."), icon=mc('mossy_stone_bricks')),
    q('exp_asile', 'exp_keepkayra', 'n', lieu('dungeons_arise:plague_asylum'), ('Asile des pestiférés', 'Plague Asylum'),
      ("L'endroit le plus sinistre des bois. Emporte du lait.", "The grimmest place in the woods. Bring milk."), icon=mc('milk_bucket')),
    q('exp_celeste', 'exp_asile', 'f', lieu('dungeons_arise:heavenly_challenger'), ('Le défi céleste', 'Heavenly Challenger'),
      ("Un monument dans les airs, au-dessus des savanes et des bois. Le voir est une chose, y monter en est une autre.", "A monument in the sky, above savannas and woods. Seeing it is one thing, climbing it another."), icon=mc('quartz_block')),
]

GRID_FORTERESSES = '''
.     campillager moulin        fortillager .
.     taverneg    ancientemple  monastere   .
forts dirigeable  nidmeca       fonderie    .
.     mines       brulees       shiraz      .
.     colisee     keepkayra     asile       celeste
'''

# --- 10. Épopées : Epic Dungeons, Dungeon Crawl, Illager Invasion -----------------------------------------------

EPOPEES = [
    q('exp_epopee', '', 'p', ('check',), ('Les épopées', 'Sagas'),
      ("Des donjons à la chaîne, du petit au géant, selon le climat.",
       "Dungeons in a chain, small to giant, by climate."),
      icon=mc('golden_sword')),
    q('exp_crawl', 'exp_epopee', 'n', lieu('dungeoncrawl:dungeon'), ('Le donjon sans fin', 'Dungeon Crawl'),
      ("Des étages de salles et de générateurs sous terre. Plus tu descends, plus c'est dur.",
       "Floors of rooms and spawners underground. Deeper is harder."),
      icon=mc('spawner')),
    q('exp_epetit', 'exp_epopee', 'p', lieu('epic:small_plains_dungeon'), ('Petit donjon', 'Small Dungeon'),
      ("Dans les plaines, très fréquent.", "On plains, very common."), icon=mc('cobblestone')),
    q('exp_emoyen', 'exp_epetit', 'p', lieu('epic:medium_plains_dungeon'), ('Donjon moyen', 'Medium Dungeon'),
      ("La même famille, plus grande.", "Same family, larger."), icon=mc('stone_bricks')),
    q('exp_egrand', 'exp_emoyen', 'p', lieu('epic:large_dungeon'), ('Le grand donjon', 'Great Dungeon'),
      ("La version géante des plaines.", "The giant plains version."), icon=mc('chiseled_stone_bricks')),
    q('exp_obelisque', 'exp_egrand', 'p', lieu('epic:plains_obelisk'), ("L'obélisque", 'Obelisk'),
      ("Une aiguille de pierre qu'on repère de loin.", "A stone needle seen from afar."), icon=mc('smooth_stone')),
    q('exp_esable', 'exp_epopee', 'p', lieu('epic:small_sand_dungeon'), ('Donjon des sables', 'Sand Dungeon'),
      ("La variante du désert.", "The desert variant."), icon=mc('smooth_sandstone')),
    q('exp_egsable', 'exp_esable', 'p', lieu('epic:large_sand_dungeon'), ('Géant des sables', 'Sand Giant'),
      ("Le grand donjon ensablé.", "The great buried dungeon."), icon=mc('red_sandstone')),
    q('exp_eglace', 'exp_epopee', 'p', lieu('epic:small_ice_dungeon'), ('Donjon de glace', 'Ice Dungeon'),
      ("La variante des terres froides.", "The cold-land variant."), icon=mc('snow_block')),
    q('exp_egglace', 'exp_eglace', 'p', lieu('epic:large_ice_dungeon'), ('Géant de glace', 'Ice Giant'),
      ("Le grand donjon gelé.", "The great frozen dungeon."), icon=mc('blue_ice')),
    q('exp_dedale', 'exp_epopee', 'n', lieu('illagerinvasion:labyrinth'), ('Le labyrinthe', 'Labyrinth'),
      ("Un dédale d'illageois : note ta route avec des torches.", "An illager maze: mark your way with torches."), icon=mc('torch')),
    q('exp_illusion', 'exp_dedale', 'p', lieu('illagerinvasion:illusioner_tower'), ("La tour d'illusion", 'Illusioner Tower'),
      ("Dans les forêts sombres et les taïgas. Ses habitants se dédoublent.", "In dark forests and taigas. Its dwellers split in two."), icon=mc('bow')),
    q('exp_manoir', 'exp_illusion', 'g', lieu(mc('mansion')), ('Le manoir', 'Woodland Mansion'),
      ("Rarissime. Un cartographe villageois vend la carte qui y mène ; les Évocateurs y gardent le totem d'immortalité.",
       "Extremely rare. A cartographer villager sells a map to it; Evokers there hold the totem of undying."),
      icon=mc('totem_of_undying')),
]

GRID_EPOPEES = '''
.      crawl    .        .        .
.      epetit   emoyen   egrand   obelisque
epopee esable   egsable  .        .
.      eglace   egglace  .        .
.      dedale   illusion manoir   .
'''

# --- 11. Le Nether ----------------------------------------------------------------------------------------------

NETHER = [
    q('exp_portail', '', 'n', [visite(mc('the_nether')), it(mc('flint_and_steel'))], ('Le portail', 'Nether Portal'),
      ("Un cadre d'obsidienne allumé au briquet. Dans le Nether, un bloc parcouru en vaut huit à la surface.",
       "An obsidian frame lit with flint and steel. One block walked in the Nether equals eight above."),
      icon=mc('obsidian')),
    q('exp_karmin', 'exp_portail', 'p', [biome(mc('crimson_forest')), it(mc('crimson_stem'), 16)], ('Forêt carmin', 'Crimson Forest'),
      ("Du bois qui ne brûle pas. Gare aux hoglins.", "Wood that does not burn. Watch for hoglins."), icon=mc('crimson_stem')),
    q('exp_biscornu', 'exp_karmin', 'p', [biome(mc('warped_forest')), it(mc('warped_stem'), 16)], ('Forêt biscornue', 'Warped Forest'),
      ("Le coin le plus sûr : les Endermen y donnent leurs perles.", "The safest spot: Endermen give their pearls."), icon=mc('warped_stem')),
    q('exp_ames', 'exp_biscornu', 'p', [biome(mc('soul_sand_valley')), it(mc('soul_sand'), 32)], ('Vallée des âmes', 'Soul Sand Valley'),
      ("Sable des âmes, squelettes et fossiles.", "Soul sand, skeletons and fossils."), icon=mc('soul_sand')),
    q('exp_basalte', 'exp_ames', 'p', [biome(mc('basalt_deltas')), it(mc('basalt'), 32)], ('Deltas de basalte', 'Basalt Deltas'),
      ("Colonnes, lave et sauts périlleux.", "Pillars, lava and risky jumps."), icon=mc('basalt')),
    q('exp_forteresse', 'exp_portail', 'n', lieu(mc('fortress')), ('La forteresse', 'Nether Fortress'),
      ("Des ponts de briques rouges où rôdent les Blazes.", "Red brick bridges where Blazes lurk."), icon=mc('nether_bricks')),
    q('exp_bastion', 'exp_forteresse', 'n', lieu(mc('bastion_remnant')), ('Le bastion', 'Bastion Remnant'),
      ("Le fief des piglins : porte une pièce d'or, ou cours.", "Piglin turf: wear a gold piece, or run."), icon=mc('gilded_blackstone')),
    q('exp_debris', 'exp_bastion', 'n', it(mc('netherite_ingot'), 1), ('La netherite', 'Netherite'),
      ("Débris antiques fondus puis alliés à l'or. Elle servira à la combinaison qui brave Vénus.",
       "Smelted ancient debris alloyed with gold. It will feed the suit that braves Venus.")),
    q('exp_infernal', 'exp_portail', 'p', [biome(bop('undergrowth')), it(bop('hellbark_log'), 16)], ('Sous-bois infernal', 'Undergrowth'),
      ("Biomes O' Plenty : du bois **d'écorce infernale**.", "Biomes O' Plenty: **hellbark** wood."), icon=bop('hellbark_log')),
    q('exp_cristal', 'exp_infernal', 'p', biome(bop('crystalline_chasm')), ('Gouffre de cristal', 'Crystal Chasm'),
      ("Des parois de cristaux roses.", "Walls of pink crystals."), icon=bop('rose_quartz_cluster')),
    q('exp_spirale', 'exp_cristal', 'n', lieu('explorify:black_spiral'), ('La spirale noire', 'Black Spiral'),
      ("Une tour en vrille dans les terres de Biomes O' Plenty.", "A twisting tower in Biomes O' Plenty lands."), icon=mc('blackstone')),
    q('exp_citadelle', 'exp_spirale', 'p', lieu('dungeons_enhanced:black_citadel'), ('La citadelle noire', 'Black Citadel'),
      ("Une forteresse sombre des mêmes contrées.", "A dark fortress of the same lands."), icon=mc('polished_blackstone_bricks')),
    q('exp_bateauinf', 'exp_portail', 'p', lieu(fo('hell_boat')), ('La barque infernale', 'Hell Boat'),
      ("Une épave échouée dans le Nether. Elle transporte une **statue d'Anu** : garde-la en mémoire.", "A wreck stranded in the Nether. It carries an **Anu statue**: remember it."),
      icon=mc('crimson_planks')),
]

GRID_NETHER = '''
.       karmin     biscornu ames       basalte
.       forteresse bastion  debris     .
portail infernal   cristal  spirale    citadelle
.       bateauinf  .        .          .
'''

# --- 12. Les abysses et l'End -----------------------------------------------------------------------------------

ABYSSES = [
    q('exp_abime', '', 'n', biome(mc('deep_dark')), ("Le noir d'en bas", 'Deep Dark'),
      ("Sous les montagnes, le **sculk**. Marche accroupi : le bruit réveille le Warden.",
       "Below mountains lies **sculk**. Sneak: noise wakes the Warden."),
      icon=mc('sculk_sensor')),
    q('exp_cite', 'exp_abime', 'g', lieu(mc('ancient_city')), ('La cité antique', 'Ancient City'),
      ("La cité engloutie, et son grand cadre d'ardoise renforcée. Ne creuse rien de bruyant.",
       "The drowned city and its great reinforced deepslate frame. Make no noise."),
      icon=mc('sculk_catalyst')),
    q('exp_coeur', 'exp_cite', 'g', 'deeperdarker:heart_of_the_deep', ('Cœur des profondeurs', 'Heart of the Deep'),
      ("Le Warden le laisse en tombant. Applique-le sur le grand cadre de la cité : le portail vers **l'Otherside** s'ouvre.",
       "The Warden drops it. Use it on the city's great frame: the portal to the **Otherside** opens.")),
    q('exp_otherside', 'exp_coeur', 'g', visite('deeperdarker:otherside'), ("L'Otherside", 'The Otherside'),
      ("Un monde de sculk sous la roche-mère. Rien n'y est amical.",
       "A sculk world below bedrock. Nothing there is friendly."),
      icon='deeperdarker:sculk_stone'),
    q('exp_foretecho', 'exp_otherside', 'p', [biome('deeperdarker:echoing_forest'), it('deeperdarker:echo_log', 16)], ("La forêt d'écho", 'Echoing Forest'),
      ("Rapporte du **bois d'écho** ; des villages s'y cachent.", "Bring back **echo wood**; villages hide there."), icon='deeperdarker:echo_log'),
    q('exp_caverne', 'exp_otherside', 'p', biome('deeperdarker:blooming_caverns'), ('Cavernes en fleurs', 'Blooming Caverns'),
      ("Les donjons de l'Otherside s'y creusent.", "Otherside dungeons are dug there."), icon='deeperdarker:blooming_sculk_stone'),
    q('exp_templeabime', 'exp_otherside', 'n', lieu('deeperdarker:ancient_temple'), ('Temple des abysses', 'Abyss Temple'),
      ("Dans les Deeplands. Il renferme un **transmetteur sculk**, un coffre à distance.",
       "In the Deeplands. It holds a **sculk transmitter**, a remote chest."),
      icon='deeperdarker:sculk_stone_bricks'),
    q('exp_transmetteur', 'exp_templeabime', 'n', 'deeperdarker:sculk_transmitter', ('Le transmetteur', 'Sculk Transmitter'),
      ("Lie-le à un coffre, puis ouvre ce coffre à distance avec la touche dédiée (voir les commandes).",
       "Link it to a chest, then open that chest from afar with its keybind (see controls).")),
    q('exp_donjonecho', 'exp_caverne', 'p', lieu('pv:dungeon_deeperdarker_sculk'), ('Donjon de sculk', 'Sculk Dungeon'),
      ("Dans les cavernes en fleurs. Prévois soins et lumière.", "In blooming caverns. Bring healing and light."), icon='deeperdarker:gloomy_sculk'),
    q('exp_villageecho', 'exp_foretecho', 'p', lieu('pv:village_deeperdarker_echoing'), ("Village d'écho", 'Echo Village'),
      ("Très rare, dans la forêt d'écho.", "Very rare, in the echoing forest."), icon='deeperdarker:echo_planks'),
    q('exp_oeil', 'exp_abime', 'n', it(mc('ender_eye'), 12), ("Les yeux de l'Ender", 'Eyes of Ender'),
      ("Poudre de Blaze et perle. Lance-les : ils filent vers la forteresse enfouie.",
       "Blaze powder and pearl. Throw them: they fly to the buried stronghold.")),
    q('exp_stronghold', 'exp_oeil', 'n', lieu(mc('stronghold')), ('La forteresse enfouie', 'Stronghold'),
      ("Elle garde le portail de l'End.", "It guards the End portal."), icon=mc('end_portal_frame')),
    q('exp_end', 'exp_stronghold', 'g', ('advancement', 'minecraft:story/enter_the_end'), ("L'End", 'The End'),
      ("Douze yeux dans le cadre, et l'on tombe de l'autre côté. Le dragon t'attend.",
       "Twelve eyes in the frame and you fall through. The dragon waits."),
      icon=mc('end_stone')),
    q('exp_endcite', 'exp_end', 'n', lieu(mc('end_city')), ("La cité de l'End", 'End City'),
      ("Au-delà des portails de l'île centrale. Coquilles de shulker et navires aux élytres.",
       "Beyond the gateways of the main island. Shulker shells and ships with elytra."),
      icon=mc('purpur_block')),
    q('exp_shulker', 'exp_endcite', 'p', mc('shulker_box'), ('La boîte de shulker', 'Shulker Box'),
      ("Deux coquilles et un coffre : un sac qui garde son contenu. L'outil de tout grand voyageur.",
       "Two shells and a chest: a box that keeps its contents. Every great traveller's tool.")),
    q('exp_voliere', 'exp_end', 'p', lieu('dungeons_arise:aviary'), ('La volière', 'The Aviary'),
      ("Une structure immense, sur les terres de l'End.", "A huge structure on the End lands."), icon=mc('end_rod')),
]

GRID_ABYSSES = '''
.     .     .     .          foretecho     villageecho .
.     cite  coeur otherside  caverne       donjonecho  .
abime .     .     .          templeabime   transmetteur .
.     oeil  stronghold end   endcite       shulker     .
.     .     .     .          voliere       .           .
'''

# --- 13. La préhistoire -----------------------------------------------------------------------------------------

PREHISTOIRE = [
    q('exp_fossile', '', 'p', it(fo('fossil_bio'), 3), ('Les fossiles', 'Fossils'),
      ("Sous terre, des blocs fossiles. Casse-les : ils livrent des **os** et des fragments anciens. C'est le début de l'archéologie.",
       "Underground lie fossil blocks. Break them for **bones** and old fragments. Archaeology begins.")),
    q('exp_tamis', 'exp_fossile', 'p', fo('sifter'), ('Le tamis', 'Sifter'),
      ("Il trie la terre et le sable et en tire de petits trésors.", "It sifts dirt and sand for small treasures.")),
    q('exp_analyseur', 'exp_fossile', 'n', fo('analyzer'), ("L'analyseur", 'Analyzer'),
      ("Fer, redstone et un fossile. Il lit les fossiles et en tire de l'**ADN**, des graines ou des tablettes.",
       "Iron, redstone and a fossil. It reads fossils into **DNA**, seeds or tablets.")),
    q('exp_adn', 'exp_analyseur', 'n', fo('triceratops_dna'), ("L'ADN", 'DNA'),
      ("Analyse des fossiles et des os jusqu'à obtenir un brin de tricératops (ou collectionne les autres espèces).",
       "Analyse fossils and bones until you get triceratops DNA (or collect other species).")),
    q('exp_cuve', 'exp_adn', 'n', fo('culture_vat'), ('La cuve', 'Culture Vat'),
      ("Elle cultive l'ADN en œufs ou en embryons. Un essai peut échouer : recommence.",
       "It grows DNA into eggs or embryos. It can fail: try again.")),
    q('exp_oeuf', 'exp_cuve', 'g', fo('egg_item_triceratops'), ("L'œuf", 'The Egg'),
      ("Pose l'œuf au chaud. Un dinosaure naîtra ; donne-lui à manger.", "Set the egg somewhere warm. A dinosaur hatches; feed it.")),
    q('exp_mangeoire', 'exp_oeuf', 'n', [it(fo('feeder')), it(fo('dinopedia'))], ("L'élevage", 'Rearing'),
      ("La **mangeoire** nourrit le troupeau ; le **Dinopédia** dit tout de ton animal.",
       "The **feeder** feeds the herd; the **Dinopedia** tells all about your beast."),
      icon=fo('feeder')),
    q('exp_plantes', 'exp_analyseur', 'p', it(fo('fossil_plant'), 2), ('La flore disparue', 'Lost Flora'),
      ("Les fossiles de plantes donnent des graines anciennes, ranimées dans la cuve.", "Plant fossils give ancient seeds, revived in the vat.")),
    q('exp_goudron', 'exp_tamis', 'p', it(fo('tar_drop'), 4), ('Le goudron', 'Tar'),
      ("Des fosses à goudron s'ouvrent dans les plaines et marais. Attention aux gelées noires.", "Tar pits open on plains and swamps. Beware the black slimes.")),
    q('exp_permafrost', 'exp_goudron', 'n', fo('frozen_meat'), ('La viande gelée', 'Frozen Meat'),
      ("Dans le **permafrost** des terres froides. Analyse-la pour l'ADN du Cénozoïque : mammouths et autres géants.",
       "Found in cold **permafrost**. Analyse it for Cenozoic DNA: mammoths and other giants.")),
    q('exp_volcanfossil', 'exp_permafrost', 'p', biome(fo('volcano')), ('Le volcan ancien', 'Ancient Volcano'),
      ("Un relief de cendre et de roche volcanique, propre à la préhistoire.", "Ash and volcanic rock, a prehistoric landscape."), icon=fo('volcanic_rock')),
]

GRID_PREHISTOIRE = '''
.       analyseur adn        cuve    oeuf          mangeoire
.       .         plantes    .       .             .
fossile tamis     goudron    permafrost volcanfossil .
'''

# --- 13 bis. Les reliques d'Anu ----------------------------------------------------------------------------------

RELIQUES = [
    q('exp_azteque', '', 'p', lieu(fo('aztec_temple')), ('Temple aztèque', 'Aztec Temple'),
      ("Dans les jungles : fragments de reliques et tablettes.", "In jungles: relic scraps and tablets."), icon=mc('mossy_cobblestone')),
    q('exp_academie', 'exp_azteque', 'n', lieu(fo('egyptian_academy')), ("L'académie", 'Egyptian Academy'),
      ("Dans les déserts : la gemme de **scarabée** s'y trouve parfois.", "In deserts: a **scarab gem** sometimes waits."), icon=mc('chiseled_sandstone')),
    q('exp_reliques', 'exp_azteque', 'p', [it(fo('relic_scrap'), 4), it(fo('worktable'))], ("L'établi d'archéologie", 'Archaeology Bench'),
      ("À l'**établi d'archéologie**, les fragments de reliques réparent épées, casques et figurines brisées.",
       "At the **archaeology workbench**, relic scraps repair broken swords, helmets and figurines."),
      icon=fo('worktable')),
    q('exp_tablette', 'exp_academie', 'p', 'fossil:stone_tablet', ('La tablette', 'Stone Tablet'),
      ("Passe un fragment de relique à l'analyseur ; les coffres des temples en cachent aussi.",
       "Feed a relic scrap to the analyser; temple chests hide some too.")),
    q('exp_gemme', 'exp_academie', 'p', 'fossil:scarab_gem', ('La gemme scarabée', 'Scarab Gem'),
      ("Rare : blocs fossiles, académie ou maison d'archéologue. **Elle ouvre le sarcophage.**",
       "Rare: fossil blocks, academy or archaeologist house. **It opens the sarcophagus.**")),
    q('exp_epee', 'exp_reliques', 'n', fo('ancient_sword'), ("L'épée antique", 'Ancient Sword'),
      ("Répare une épée brisée avec les reliques. Anu le dieu n'en sera pas content.", "Repair a broken sword with relics. The god Anu will not like it.")),
    q('exp_casque', 'exp_reliques', 'p', 'fossil:ancient_helmet', ('Le casque antique', 'Ancient Helmet'),
      ("Comme l'épée, il se répare à l'établi d'archéologie : casque brisé et fragments de reliques.",
       "Like the sword, it is repaired at the archaeology workbench: broken helmet plus relic scraps.")),
    q('exp_figurine', 'exp_epee', 'n', ('advancement', 'fossil:fossil/figurines'), ('Les figurines', 'Figurines'),
      ("Les coffres des temples aztèques et de l'académie en cachent. Autour d'une **statue d'Anu** (à bord des barques infernales du Nether) : quatre figurines aux angles, de la redstone sur les quatre côtés.",
       "Aztec temple and academy chests hide them. Around an **Anu statue** (aboard Nether hell boats): four figurines at the corners, redstone on the four sides."),
      icon=fo('figurine_zombie_pristine')),
    q('exp_antre', 'exp_figurine', 'g', visite(fo('anu_lair')), ("L'antre d'Anu", "Anu's Lair"),
      ("La statue ouvre un portail vers le tombeau d'un faux dieu. Le sarcophage s'ouvre avec une gemme de scarabée.",
       "The statue opens a portal to a false god's tomb. The sarcophagus opens with a scarab gem."),
      icon=fo('ancient_stone_bricks')),
    q('exp_anu', 'exp_antre', 'f', ('kill', fo('anu_boss'), 1), ('Ni dieux ni maîtres', 'No Gods, No Masters'),
      ("Abats Anu. Sa clé ouvre le coffre antique et ses secrets du temps.", "Slay Anu. His key opens the ancient chest and its secrets of time."),
      icon=fo('ancient_key')),
]

GRID_RELIQUES = '''
.       academie tablette .    .     .
azteque reliques epee figurine antre anu
.       .        gemme .       .     .
.       .        casque .      .     .
'''

# --- 14. Les Rampants -------------------------------------------------------------------------------------------

RAMPANTS = [
    q('exp_phalene', '', 'n', ('kill', 'arphex:spider_moth', 1), ("L'Araignée-Phalène", 'Spider Moth'),
      ("Les **Rampants** : une dimension sous le monde, grouillante d'arthropodes. La clé s'arrache à l'Araignée-Phalène. Viens très bien armé.",
       "**The Crawling**: a dimension under the world, crawling with arthropods. Its key is torn from the Spider Moth. Come very well armed."),
      icon='arphex:abyssal_crystal'),
    q('exp_rodeur', 'exp_phalene', 'n', ('kill', 'arphex:spider_prowler', 4), ('Les Rôdeurs', 'Prowlers'),
      ("Quatre mini-boss à la chasse : leurs quatre éclats, à l'établi, font un second **cristal abyssal**.", "Four minibosses to hunt: their four shards make a second **abyssal crystal** at the bench."),
      icon='arphex:abyssal_shard'),
    q('exp_cristalab', 'exp_phalene', 'p', 'arphex:abyssal_crystal', ('Le cristal abyssal', 'Abyssal Crystal'),
      ("La Phalène le laisse en mourant. Garde-le : il allume le portail des Rampants.",
       "The Moth drops it when it dies. Keep it: it lights the Crawling portal.")),
    q('exp_tunnelier', 'exp_cristalab', 'p', 'arphex:tectonic_tunneler', ('Le tunnelier', 'Tectonic Tunneler'),
      ("La reine termite, mini-boss de donjon, le laisse : une pioche qui ouvre des passages de 2 x 1. Accroupi, elle mine un seul bloc.",
       "The termite queen, a dungeon miniboss, drops it: a pickaxe that bores 2x1 passages. Sneak to mine one block."),
      ),
    q('exp_fleau', 'exp_tunnelier', 'n', 'arphex:bane_of_the_darkness', ('Fléau des ténèbres', 'Bane of Darkness'),
      ("Gardé sur toi, il écarte obscurité et terreur et ralentit l'Araignée-Phalène. Prends-le avant de descendre.",
       "Carried with you, it wards off darkness and terror and slows the Spider Moth. Take it before going down.")),
    q('exp_compas', 'exp_phalene', 'n', 'arphex:crawling_compass', ('La boussole rampante', 'Crawling Compass'),
      ("Antenne, boussole et lingot de netherite, empilés. Elle mène au portail puis guide dans les profondeurs.",
       "Antenna, compass and netherite ingot stacked. It leads to the portal and guides below.")),
    q('exp_chateau_r', 'exp_compas', 'n', lieu('arphex:crawling_castle'), ('Le château rampant', 'Crawling Castle'),
      ("Rarissime. Son portail s'allume au cristal abyssal.", "Extremely rare. Its portal lights with an abyssal crystal."),
      icon='arphex:silken_stone'),
    q('exp_rampante', 'exp_chateau_r', 'n', visite('arphex:the_crawling'), ('La descente', 'The Descent'),
      ("Trois strates superposées, chacune plus hostile.", "Three stacked layers, each more hostile."), icon='arphex:crawling_altar'),
    q('exp_strate1', 'exp_rampante', 'p', lieu('arphex:layer_one_dungeon'), ('Première strate', 'First Layer'),
      ("Le donjon de la canopée rampante ouvre la route du dessous.", "The canopy dungeon opens the way down."), icon='arphex:crawling_clay'),
    q('exp_strate2', 'exp_strate1', 'n', lieu('arphex:layer_two_dungeon'), ('Deuxième strate', 'Second Layer'),
      ("Le complexe crypté mène à la dernière.", "The cryptic complex leads to the last."), icon='arphex:crawling_clay'),
    q('exp_strate3', 'exp_strate2', 'f', lieu('arphex:layer_three_dungeon'), ('Le désert décadent', 'Decadent Desert'),
      ("Le fond des Rampants. Personne n'en parle à voix haute.", "The bottom of the Crawling. Nobody speaks of it aloud."), icon='arphex:abyssal_crystal'),
]

GRID_RAMPANTS = '''
phalene compas    chateau_r rampante strate1 strate2 strate3
.       rodeur    .         .        .       .       .
.       cristalab tunnelier fleau    .       .       .
'''

# --- 15. La forge spatiale (Ad Astra) ---------------------------------------------------------------------------

FORGE = [
    q('exp_espace', '', 'p', ('check',), ('Vers les étoiles', 'To the Stars'),
      ("Les Skyzer ont quitté le sol. Ad Astra refait leur chemin : courant, acier, puis fusée. Chaque étape ouvre la suivante.",
       "The Skyzer left the ground. Ad Astra retraces it: power, steel, then rocket. Each step opens the next."),
      icon=aa('wrench')),
    q('exp_generateur', 'exp_espace', 'p', aa('coal_generator'), ('Le générateur', 'Coal Generator'),
      ("Le plus simple des générateurs : il brûle du combustible et alimente les machines.",
       "The simplest generator: it burns fuel and powers the machines.")),
    q('exp_compresseur', 'exp_generateur', 'n', aa('compressor'), ('Le compresseur', 'Compressor'),
      ("Fer et pistons. Sous courant, il presse les lingots en **plaques**.",
       "Iron and pistons. With power it presses ingots into **plates**.")),
    q('exp_plaquefer', 'exp_compresseur', 'p', it(aa('iron_plate'), 16), ('Plaques de fer', 'Iron Plates'),
      ("Elles entrent dans le haut-fourneau, la clé et l'établi de la NASA.",
       "They go into the blast furnace, the wrench and the NASA bench.")),
    q('exp_hautfourneau', 'exp_plaquefer', 'g', aa('etrionic_blast_furnace'), ('Haut-fourneau', 'Blast Furnace'),
      ("Plaques de fer, haut-fourneau et redstone. En mode **alliage**, il fait de l'acier avec du fer et du charbon.",
       "Iron plates, a blast furnace and redstone. In **alloying** mode it makes steel from iron and coal.")),
    q('exp_acier', 'exp_hautfourneau', 'n', it(aa('steel_ingot'), 64), ("L'acier", 'Steel'),
      ("Il en faut beaucoup : la coque d'une fusée compte 54 lingots à elle seule, sans les plaques.",
       "You need plenty: a rocket hull alone takes 54 ingots, plates aside.")),
    q('exp_blocacier', 'exp_acier', 'p', it(aa('steel_block'), 6), ("Les blocs d'acier", 'Steel Blocks'),
      ("Neuf lingots par bloc. Mets-en six de côté pour la coque de la fusée.",
       "Nine ingots per block. Set six aside for the rocket hull.")),
    q('exp_plaqueacier', 'exp_acier', 'n', it(aa('steel_plate'), 32), ("Les plaques d'acier", 'Steel Plates'),
      ("Compressées à partir de l'acier : la matière de base de tout l'équipement spatial.",
       "Pressed from steel: the base of all space gear.")),
    q('exp_cle_aa', 'exp_plaquefer', 'p', [it(aa('wrench')), it(aa('iron_rod'), 8)], ('Clé et barres', 'Wrench and Rods'),
      ("La **clé** règle câbles et tuyaux ; les barres de fer soutiennent l'établi.",
       "The **wrench** sets cables and pipes; iron rods hold up the bench."),
      icon=aa('wrench')),
    q('exp_cable', 'exp_compresseur', 'p', it(mc('redstone'), 32), ('La redstone', 'Redstone'),
      ("Machines et condensateurs en mangent : fais tes réserves avant la suite.",
       "Machines and capacitors eat it: stock up before going on.")),
]

GRID_FORGE = '''
espace generateur compresseur plaquefer hautfourneau acier plaqueacier
.      .          .           .         cle_aa       .     .
.      .          .           cable     .            .     blocacier
'''

# --- 16. La fusée -----------------------------------------------------------------------------------------------

FUSEE = [
    q('exp_chantier', '', 'p', it(aa('steel_plate'), 16), ('Le chantier', 'The Launch Yard'),
      ("Avec l'acier de la forge : carburant, combinaison, fusée et pas de tir. Rien ne se laisse au hasard dans le vide.",
       "With forge steel: fuel, suit, rocket and pad. Nothing is left to chance in the void.")),
    q('exp_raffinerie', 'exp_chantier', 'n', aa('fuel_refinery'), ('La raffinerie', 'Fuel Refinery'),
      ("Plaques d'acier, seau et four. Elle change le pétrole en carburant.",
       "Steel plates, a bucket and a furnace. It turns oil into fuel.")),
    q('exp_petrole', 'exp_raffinerie', 'p', aa('oil_bucket'), ('Le pétrole', 'Oil'),
      ("Il stagne dans les **océans** ; des puits de forage s'y dressent. Remplis un seau.",
       "It pools in the **oceans**; oil wells stand there. Fill a bucket.")),
    q('exp_carburant', 'exp_petrole', 'n', aa('fuel_bucket'), ('Le carburant', 'Rocket Fuel'),
      ("La raffinerie alimentée distille le pétrole. Une fusée en réclame plusieurs seaux.",
       "The powered refinery distils oil. A rocket needs several buckets.")),
    q('exp_ossature', 'exp_chantier', 'p', [it(aa('engine_frame')), it(aa('fan'))], ('Cadre et turbine', 'Frame and Fan'),
      ("Acier et barres : les organes du moteur.", "Steel and rods: the guts of the engine."), icon=aa('engine_frame')),
    q('exp_moteur', 'exp_ossature', 'n', aa('steel_engine'), ('Le moteur', 'Steel Engine'),
      ("Cadre, turbine et plaques d'acier.", "Frame, fan and steel plates.")),
    q('exp_reservoir', 'exp_chantier', 'p', it(aa('gas_tank')), ('La bouteille', 'Gas Tank'),
      ("Plaques de fer et barre. Elle sert aux réservoirs, à la combinaison et au chargeur d'oxygène.",
       "Iron plates and a rod. Used by rocket tanks, suit and oxygen loader.")),
    q('exp_cuves', 'exp_reservoir', 'p', it(aa('steel_tank'), 2), ('Les réservoirs', 'Steel Tanks'),
      ("Deux réservoirs d'acier pour le carburant de la fusée.", "Two steel tanks for the rocket's fuel.")),
    q('exp_nez', 'exp_chantier', 'p', [it(aa('rocket_nose_cone')), it(aa('rocket_fin'), 4)], ('Nez et ailerons', 'Nose and Fins'),
      ("Le nez demande un paratonnerre ; quatre ailerons s'obtiennent d'un coup.", "The nose needs a lightning rod; fins come four at a time."),
      icon=aa('rocket_nose_cone')),
    q('exp_etabli', 'exp_chantier', 'n', aa('nasa_workbench'), ('Établi de la NASA', 'NASA Workbench'),
      ("Blocs et plaques d'acier, barres de fer. **Les fusées ne s'assemblent qu'ici.**",
       "Steel blocks and plates, iron rods. **Rockets are only built here.**")),
    q('exp_oxygene', 'exp_reservoir', 'n', aa('oxygen_loader'), ("Chargeur d'oxygène", 'Oxygen Loader'),
      ("Il tire l'oxygène de l'eau et remplit combinaisons et bouteilles.", "It draws oxygen from water to fill suits and tanks.")),
    q('exp_combi', 'exp_oxygene act_ciel_bouteille', 'n', [it(aa('space_helmet')), it(aa('space_suit')), it(aa('space_pants')), it(aa('space_boots'))],
      ('La combinaison', 'Space Suit'),
      ("Acier et laine. Glisse les quatre pièces dans l'**Équipement spatial** (dernier bouton à côté de l'inventaire), avec **masque, harnais et réservoirs pleins** : portée sur toi, elle ne donne pas d'air.",
       "Steel and wool. Put all four pieces in **Space Equipment** (last button beside the inventory), with **mask, harness and filled tanks**: simply worn, it gives no air."),
      icon=aa('space_helmet')),
    q('exp_pas', 'exp_etabli', 'p', it(aa('launch_pad')), ('Le pas de tir', 'Launch Pad'),
      ("La fusée se pose dessus. Une impulsion de redstone peut la lancer.", "The rocket stands on it. A redstone pulse can launch it.")),
    q('exp_fusee1', 'exp_moteur exp_cuves exp_nez exp_etabli', 'g', aa('tier_1_rocket'), ('La première fusée', 'First Rocket'),
      ("Six blocs d'acier, quatre ailerons, deux réservoirs, un nez et un moteur. Pose-la, Maj + clic pour le carburant.",
       "Six steel blocks, four fins, two tanks, a nose and an engine. Place it, shift-click to load fuel.")),
]

GRID_FUSEE = '''
.        raffinerie petrole carburant
.        ossature   moteur  .
chantier reservoir  cuves   fusee1
.        nez        .       .
.        etabli     pas     .
.        .          oxygene combi
'''

# --- 17. La Lune et Mars ----------------------------------------------------------------------------------------

LUNE = [
    q('exp_lune', '', 'g', visite(aa('moon')), ('Premier pas', 'One Small Step'),
      ("La fusée de niveau 1 atteint la **Lune** : ni air, ni chaleur, gravité faible. Garde de l'oxygène pour le retour.",
       "A tier 1 rocket reaches the **Moon**: no air, no warmth, low gravity. Keep oxygen for the way back."),
      icon=aa('moon_stone')),
    q('exp_fromage', 'exp_lune', 'p', it(aa('cheese'), 8), ('Le fromage lunaire', 'Moon Cheese'),
      ("La Lune est faite de fromage, au moins un peu : fonds son minerai.", "The Moon is partly cheese: smelt its ore.")),
    q('exp_villagelune', 'exp_lune', 'n', lieu(aa('lunarian_village')), ('Village lunarien', 'Lunarian Village'),
      ("Les habitants de la Lune ont bâti leurs villages sur la poussière grise.", "Moon folk built their villages on the grey dust."), icon=aa('moon_stone_bricks')),
    q('exp_donjonlune', 'exp_villagelune', 'p', lieu(aa('moon_dungeon')), ('Donjon lunaire', 'Moon Dungeon'),
      ("Sous la poussière grise, des salles anciennes.", "Under the grey dust, ancient halls."), icon=aa('polished_moon_stone')),
    q('exp_desh', 'exp_lune', 'n', it(aa('desh_ingot'), 54), ('Le desh', 'Desh'),
      ("Le métal de la Lune. Fonds le minerai ; il faut 54 lingots pour la coque suivante, plus des plaques.",
       "The Moon's metal. Smelt the ore; the next hull takes 54 ingots plus plates.")),
    q('exp_plaquedesh', 'exp_desh', 'p', it(aa('desh_plate'), 8), ('Les plaques de desh', 'Desh Plates'),
      ("Au compresseur. Elles servent au moteur, au réservoir et au distributeur d'oxygène.",
       "Pressed in the compressor: engine, tank and oxygen distributor.")),
    q('exp_distrib', 'exp_plaquedesh', 'n', aa('oxygen_distributor'), ("Bulle d'air", 'Oxygen Dome'),
      ("Le **distributeur d'oxygène** rend respirable une pièce bien étanche : ta base hors de la Terre.",
       "The **oxygen distributor** makes a sealed room breathable: your base off Earth.")),
    q('exp_fusee2', 'exp_plaquedesh', 'g', aa('tier_2_rocket'), ('Deuxième fusée', 'Tier 2 Rocket'),
      ("Coque de desh, moteur et réservoirs de desh. Elle ouvre **Mars**.", "Desh hull, engine and tanks. It opens **Mars**.")),
    q('exp_mars', 'exp_fusee2', 'g', visite(aa('mars')), ('La planète rouge', 'Red Planet'),
      ("Froid et sans air. La combinaison d'acier suffit encore.", "Cold and airless. The steel suit still does."), icon=aa('mars_stone')),
    q('exp_templemars', 'exp_mars', 'p', lieu(aa('mars_temple')), ('Le temple martien', 'Mars Temple'),
      ("Un édifice oublié dans les plaines rouges.", "A forgotten building on the red plains."), icon=aa('polished_mars_stone')),
    q('exp_ostrum', 'exp_mars', 'n', it(aa('ostrum_ingot'), 54), ("L'ostrum", 'Ostrum'),
      ("Le métal de Mars : la coque de la troisième fusée et la tenue anti-feu.", "Mars metal: the third hull and the fire suit.")),
    q('exp_glaceshard', 'exp_lune', 'p', it(aa('ice_shard'), 16), ('Les éclats de glace', 'Ice Shards'),
      ("Sur la Lune et Mars : le meilleur aliment du carburant cryogénique.", "On Moon and Mars: the best feed for cryo fuel.")),
]

GRID_LUNE = '''
.    glaceshard .          .       .    .
.    fromage    .          .       .    .
lune villagelune donjonlune .      .    .
.    desh       plaquedesh distrib .    .
.    .          .          fusee2  mars templemars
.    .          .          .       .    ostrum
'''

# --- 18. Au bout des étoiles ------------------------------------------------------------------------------------

LOINESPACE = [
    q('exp_combinether', '', 'n', [it(aa('netherite_space_helmet')), it(aa('netherite_space_suit')),
                                   it(aa('netherite_space_pants')), it(aa('netherite_space_boots'))],
      ('Tenue anti-chaleur', 'Netherite Space Suit'),
      ("Armure de netherite et plaques d'ostrum. Vénus brûle à plus de 400 degrés : **sans elle dans l'Équipement spatial, n'y va pas**.",
       "Netherite armour plus ostrum plates. Venus burns above 400 degrees: **do not go without it in Space Equipment**."),
      icon=aa('netherite_space_helmet')),
    q('exp_fusee3', 'exp_combinether', 'g', aa('tier_3_rocket'), ('Troisième fusée', 'Tier 3 Rocket'),
      ("Coque d'ostrum. Elle atteint **Vénus** et **Mercure**.", "Ostrum hull. It reaches **Venus** and **Mercury**.")),
    q('exp_mercure', 'exp_fusee3', 'n', visite(aa('mercury')), ('Mercure', 'Mercury'),
      ("Au plus près du soleil : les panneaux y donnent le maximum.", "Closest to the sun: solar panels peak here."), icon=aa('mercury_stone')),
    q('exp_venus', 'exp_fusee3', 'n', visite(aa('venus')), ('Vénus', 'Venus'),
      ("Une fournaise jaune, patrie des Pygros.", "A yellow furnace, home of the Pygros."), icon=aa('venus_stone')),
    q('exp_pygro', 'exp_venus', 'p', lieu(aa('pygro_village')), ('Village pygro', 'Pygro Village'),
      ("Des piglins de l'espace. Méfie-toi.", "Space piglins. Be wary."), icon=aa('venus_cobblestone')),
    q('exp_tourpygro', 'exp_pygro', 'n', lieu(aa('pygro_tower')), ('La tour pygro', 'Pygro Tower'),
      ("Leur place forte.", "Their stronghold."), icon=aa('polished_venus_stone')),
    q('exp_calorite', 'exp_venus', 'n', it(aa('calorite_ingot'), 54), ('La calorite', 'Calorite'),
      ("Le métal de Vénus, dernière marche avant l'interstellaire.", "Venus metal, the last step before interstellar.")),
    q('exp_jetsuit', 'exp_calorite', 'n', aa('jet_suit'), ('La tenue à réacteurs', 'Jet Suit'),
      ("Calorite, condensateur et moteur : la tenue de netherite, propulsée.", "Calorite, capacitor and engine: the netherite suit, jet powered.")),
    q('exp_fusee4', 'exp_calorite', 'g', aa('tier_4_rocket'), ('Quatrième fusée', 'Tier 4 Rocket'),
      ("La dernière. Elle quitte le système solaire.", "The last one. It leaves the solar system.")),
    q('exp_glacio', 'exp_fusee4', 'f', visite(aa('glacio')), ('Proxima du Centaure', 'Proxima Centauri'),
      ("**Glacio** : de l'air, de la neige, et un autre soleil. Les Skyzer voulaient aller jusque-là.",
       "**Glacio**: air, snow and another sun. The Skyzer meant to get this far."),
      icon=aa('glacio_stone')),
]

GRID_LOIN = '''
.            .      mercure  .        .      .
combinether  fusee3 venus    pygro    tourpygro .
.            .      .        calorite jetsuit .
.            .      .        .        fusee4 glacio
'''

CHAPTERS = [
    chapter('exploration_voyageur', 1, mc('compass'), ('Le voyageur', 'The Wayfarer'),
            ('Boussoles, stèles et premiers kilomètres.', 'Compasses, waystones and first miles.'), DEPART, GRID_DEPART, 'exp_', group='exploration'),
    chapter('exploration_voies', 3, mc('saddle'), ('Les voies', 'The Ways'),
            ('Barque, rails, selle et ailes.', 'Boat, rails, saddle and wings.'), VOIES, GRID_VOIES, 'exp_', group='exploration'),
    chapter('exploration_terres', 5, mc('grass_block'), ('Les terres connues', 'Known Lands'),
            ('Les biomes du vieux monde.', 'The biomes of the old world.'), TERRES, GRID_TERRES, 'exp_', group='exploration'),
    chapter('exploration_abondance', 7, bop('fir_log'), ("Terres d'abondance", 'Lands of Plenty'),
            ("Les biomes et les bois de Biomes O' Plenty.", "Biomes O' Plenty biomes and woods."), ABONDANCE, GRID_ABONDANCE, 'exp_', group='exploration'),
    chapter('exploration_lointaines', 9, bwg('sakura_log'), ('Terres lointaines', 'Distant Lands'),
            ("Les biomes de Biomes We've Gone.", "Biomes We've Gone landscapes."), LOINTAINES, GRID_LOINTAINES, 'exp_', group='exploration'),
    chapter('exploration_haltes', 11, mc('bell'), ('Les haltes', 'Waystops'),
            ('Villages, tavernes et camps.', 'Villages, taverns and camps.'), VILLAGES, GRID_VILLAGES, 'exp_', group='exploration'),
    chapter('exploration_mer', 13, mc('heart_of_the_sea'), ('Le grand large', 'The Open Sea'),
            ('Épaves, navires et temples engloutis.', 'Wrecks, ships and drowned temples.'), MER, GRID_MER, 'exp_', group='exploration'),
    chapter('exploration_donjons', 15, mc('cracked_stone_bricks'), ('Les vieux donjons', 'Old Dungeons'),
            ('Ruines et châteaux à fouiller.', 'Ruins and castles to search.'), DONJONS, GRID_DONJONS, 'exp_', group='exploration'),
    chapter('exploration_forteresses', 17, mc('spyglass'), ('Les forteresses', 'Great Strongholds'),
            ('Les géants de Dungeons Arise.', 'The giants of Dungeons Arise.'), FORTERESSES, GRID_FORTERESSES, 'exp_', group='exploration'),
    chapter('exploration_epopees', 19, mc('golden_sword'), ('Les épopées', 'Sagas'),
            ('Des donjons de toutes tailles.', 'Dungeons of all sizes.'), EPOPEES, GRID_EPOPEES, 'exp_', group='exploration'),
    chapter('exploration_nether', 21, mc('netherrack'), ('Le Nether', 'The Nether'),
            ('Forêts de feu et forteresses.', 'Fire forests and fortresses.'), NETHER, GRID_NETHER, 'exp_', group='exploration'),
    chapter('exploration_abysses', 23, mc('echo_shard'), ('Abysses et End', 'Abyss and End'),
            ("La cité antique, l'Otherside et l'End.", 'Ancient city, Otherside and the End.'), ABYSSES, GRID_ABYSSES, 'exp_', group='exploration'),
    chapter('exploration_prehistoire', 25, fo('fossil_bio'), ('La préhistoire', 'Prehistory'),
            ("Des fossiles au tombeau d'Anu.", "From fossils to Anu's tomb."), PREHISTOIRE, GRID_PREHISTOIRE, 'exp_', group='exploration'),
    chapter('exploration_reliques', 26, fo('relic_scrap'), ("Les reliques d'Anu", "Anu's Relics"),
            ('Temples, reliques et faux dieu.', 'Temples, relics and a false god.'), RELIQUES, GRID_RELIQUES, 'exp_', group='exploration'),
    chapter('exploration_rampants', 27, mc('cobweb'), ('Les Rampants', 'The Crawling'),
            ('La dimension des arthropodes.', 'The arthropod dimension.'), RAMPANTS, GRID_RAMPANTS, 'exp_', group='exploration'),
    chapter('exploration_forge', 29, aa('etrionic_blast_furnace'), ('La forge spatiale', 'Space Forge'),
            ("Courant et acier d'Ad Astra.", 'Ad Astra power and steel.'), FORGE, GRID_FORGE, 'exp_', group='exploration'),
    chapter('exploration_fusee', 31, aa('tier_1_rocket'), ('La première fusée', 'First Rocket'),
            ('Carburant, combinaison et décollage.', 'Fuel, suit and lift-off.'), FUSEE, GRID_FUSEE, 'exp_', group='exploration'),
    chapter('exploration_lune_mars', 33, aa('moon_stone'), ('La Lune et Mars', 'Moon and Mars'),
            ('Les premières planètes.', 'The first worlds.'), LUNE, GRID_LUNE, 'exp_', group='exploration'),
    chapter('exploration_etoiles', 35, aa('tier_4_rocket'), ('Au bout des étoiles', 'Edge of the Stars'),
            ("De Vénus à Proxima du Centaure.", 'From Venus to Proxima Centauri.'), LOINESPACE, GRID_LOIN, 'exp_', group='exploration'),
]
