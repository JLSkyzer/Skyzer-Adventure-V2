from fiche import chapter, quest as q

# Ressources naturelles que l'outil croit « produites seulement par recette » (une recette d'un mod les ressort).
NATURE = ['minecraft:' + n for n in (
    'oak_log spruce_log birch_log jungle_log acacia_log dark_oak_log mangrove_log cherry_log oak_leaves '
    'iron_ore copper_ore gold_ore raw_iron raw_copper raw_gold sponge snowball netherite_upgrade_smithing_template'
).split()]
# Lin : plante sauvage de Supplementaries (génération du monde), aucune recette de départ.
NATURE += ['supplementaries:flax']
# Chipped et Rechiseled : variantes obtenues à leurs établis / au ciseau (formats de recette propres, non lus).
TAILLES = [
    'chipped:' + n for n in (
        'bordered_stone carved_stone runic_carved_stone basket_woven_oak_planks crated_oak_planks '
        'ancient_oak_bookshelf ornate_leaded_glass circle_oak_glass blocky_white_wool barky_white_carpet '
        'big_lantern broken_sea_lantern blue_moss_block boo_carved_pumpkin ancient_iron_block barred_oak_door'
    ).split()
] + [
    'rechiseled:' + n for n in (
        'oak_planks_beams oak_planks_bricks andesite_bricks andesite_diagonal_bricks obsidian_bordered '
        'obsidian_brick_pattern'
    ).split()
]
# Copycats de Create: Connected : recettes « forge:conditional » (actives sans le mod Copycats+), non lues.
COPIES = ['create_connected:copycat_' + n for n in 'block slab beam wall stairs vertical_step'.split()]
SOURCES = NATURE + TAILLES + COPIES


def it(item, n=1):
    return ('item', item, n)


def pl(block, n):
    return ('place', block, n)


def k(id, tier, goals, fr, en, tfr, ten, icon=None, after=''):
    if not icon and isinstance(goals, (tuple, list)):
        first = goals[0] if isinstance(goals, list) else goals
        if first[0] == 'place':
            icon = first[1]
    return q('co_' + id, after, tier, goals, (fr, en), (tfr, ten), icon=icon)


def tree(name, order, icon, title, text, root, chains):
    """Une quête d'entrée au milieu, une branche par rangée : les traits ne se croisent pas."""
    mid = len(chains) // 2
    quests, rows = [root], []
    for r, chain in enumerate(chains):
        prev = root['id']
        row = [root['id'][3:] if r == mid else '.']
        for quest in chain:
            quest['after'] = [prev] + quest['after']
            prev = quest['id']
            quests.append(quest)
            row.append(quest['id'][3:])
        rows.append(' '.join(row))
    return chapter('construction_' + name, order, icon, title, text, quests, '\n'.join(rows), 'co_', group='construction')


# ---------------------------------------------------------------- 1. Les établis de Chipped
ETABLIS = tree(
    'etablis', 1, 'chipped:mason_table', ('Les établis', 'The Workbenches'),
    ('Sept établis Chipped, des centaines de visages pour chaque bloc.', 'Seven Chipped benches, hundreds of faces for every block.'),
    k('chantier', 'p', ('check',), 'Le chantier', 'The Building Site',
      "Les Skyzer ne bâtissaient pas en cubes nus. Chaque établi de **Chipped** reprend une famille de blocs (pierre, bois, verre, laine...) et en tire des dizaines de variantes. Choisis ton premier métier.",
      "The Skyzer never built with bare cubes. Each **Chipped** bench takes one family of blocks (stone, wood, glass, wool...) and offers dozens of variants. Pick your first craft.",
      icon='minecraft:stone_bricks'),
    [
        [k('botaniste', 'p', it('chipped:botanist_workbench'), "L'établi du botaniste", "Botanist's Workbench",
           "Il retravaille le vivant et le sol : feuilles, champignons, citrouilles, mousse, terre, sable, glace.",
           "It reworks living things and soil: leaves, mushrooms, pumpkins, moss, dirt, sand, ice."),
         k('mousse_bleue', 'p', it('chipped:blue_moss_block', 16), 'La mousse bleue', 'Blue Moss',
           "Dépose de la mousse dans l'établi : parmi les variantes, une mousse bleue pour des jardins qui ne ressemblent à aucun autre.",
           "Put moss in the bench: among the variants is a blue moss for gardens like no other.")],
        [k('tailleur', 'p', it('chipped:carpenters_table'), "L'établi du charpentier", "Carpenter's Workbench",
           "Planches, bûches, portes, trappes, échelles, tonneaux, bibliothèques : tout le bois passe par lui.",
           "Planks, logs, doors, trapdoors, ladders, barrels, bookshelves: all wood goes through it."),
         k('vannerie', 'n', pl('chipped:basket_woven_oak_planks', 48), 'Le plancher tressé', 'Woven Floor',
           "Des planches de chêne tressées comme un panier. Pose-en quarante-huit : c'est le sol d'une première grande salle.",
           "Oak planks woven like a basket. Place forty-eight: the floor of a first great hall."),
         k('vieux_livres', 'p', pl('chipped:ancient_oak_bookshelf', 8), 'La vieille librairie', 'Old Library',
           "Des bibliothèques d'un autre âge. Fabrique des bibliothèques puis passe-les à l'établi.",
           "Bookshelves from another age. Craft bookshelves, then run them through the bench.")],
        [k('verrier', 'p', it('chipped:glassblower'), 'La table du verrier', "Glassblower's Bench",
           "Verre et vitres, teintés ou non : treillis, plombs et rosaces.",
           "Glass and panes, stained or not: lattices, lead and rose patterns."),
         k('vitrail', 'n', pl('chipped:ornate_leaded_glass', 24), 'Le verre au plomb', 'Leaded Glass',
           "Un verre serti de plomb, ouvragé. Vingt-quatre blocs pour les fenêtres d'une maison qui a du caractère.",
           "Ornate glass set in lead. Twenty-four blocks for windows with character.")],
        [k('macon', 'n', it('chipped:mason_table'), 'La table du maçon', "Mason's Workbench",
           "Pierre, briques, terre cuite, béton, quartz, obsidienne : l'établi le plus utile d'un bâtisseur.",
           "Stone, bricks, terracotta, concrete, quartz, obsidian: a builder's most useful bench."),
         k('pierre_bordee', 'p', it('chipped:bordered_stone', 64), 'La pierre bordée', 'Bordered Stone',
           "Une pile entière de pierre à liseré. L'interface permet de convertir tout un lot d'un coup (**Craft All**).",
           "A full stack of rimmed stone. The screen can convert a whole batch at once (**Craft All**)."),
         k('runes', 'n', pl('chipped:runic_carved_stone', 16), 'Les runes de pierre', 'Runic Stone',
           "Des runes taillées dans la roche, comme sur les ruines qui parsèment le monde. Fais-en un autel ou un seuil.",
           "Runes cut into rock, like on the ruins scattered over the world. Make an altar or a threshold.")],
        [k('metier', 'p', it('chipped:loom_table'), 'La table du berger', "Shepherd's Workbench",
           "Laines et tapis de toutes les couleurs, en mailles, rayures ou pavés.",
           "Wool and carpets in every colour, knitted, striped or tiled."),
         k('laine_cubique', 'p', pl('chipped:blocky_white_wool', 24), 'La laine en pavés', 'Blocky Wool',
           "De la laine découpée en petits pavés : des tentures et des voiles de navire.",
           "Wool cut into small squares: for hangings and sails.")],
        [k('bricoleur', 'p', it('chipped:tinkering_table'), 'La table de bricolage', 'Tinkering Table',
           "Lanternes, lampes de redstone, lanternes marines et barreaux de fer : la lumière et le métal léger.",
           "Lanterns, redstone lamps, sea lanterns and iron bars: light and light metal."),
         k('grosse_lanterne', 'p', pl('chipped:big_lantern', 8), 'Les grosses lanternes', 'Big Lanterns',
           "Éclaire une allée avec huit grosses lanternes.",
           "Light an alley with eight big lanterns.")],
        [k('alchimiste', 'n', it('chipped:alchemy_bench'), "La paillasse d'alchimie", 'Alchemy Bench',
           "Les blocs précieux (fer, or, diamant, cuivre ciré, améthyste...) et la pierre lumineuse. Il faut une table d'enchantement pour la fabriquer.",
           "Precious blocks (iron, gold, diamond, waxed copper, amethyst...) and glowstone. It takes an enchanting table to craft."),
         k('fer_antique', 'p', pl('chipped:ancient_iron_block', 8), 'Le fer des anciens', 'Ancient Iron',
           "Un bloc de fer patiné qui paraît avoir mille ans.",
           "A weathered iron block that looks a thousand years old.")],
    ])

# ---------------------------------------------------------------- 2. Ciseau et verre
CISEAU = tree(
    'ciseau', 3, 'rechiseled:chisel', ('Le ciseau et le verre', 'Chisel and Glass'),
    ('Tailler sur place, relier les textures, ouvrir les murs à la lumière.', 'Carve in hand, join textures, open walls to light.'),
    k('ciseau', 'n', it('rechiseled:chisel'), 'Le ciseau', 'The Chisel',
      "Un lingot de fer et un bâton : le **ciseau** de Rechiseled s'ouvre d'un clic (ou d'une touche) et taille le bloc que tu lui donnes, sans établi. Une option relie les textures des blocs voisins.",
      "An iron ingot and a stick: Rechiseled's **chisel** opens with a click (or a key) and carves the block you give it, no bench needed. An option joins the textures of neighbouring blocks."),
    [
        [k('poutres', 'p', pl('rechiseled:oak_planks_beams', 32), 'Les poutres', 'Beams',
           "Taille des planches de chêne en poutres et pose-en trente-deux en plafond.",
           "Carve oak planks into beams and place thirty-two as a ceiling."),
         k('briques_bois', 'p', pl('rechiseled:oak_planks_bricks', 32), 'Les briques de bois', 'Wooden Bricks',
           "Le même chêne, monté comme de la brique.",
           "The same oak, laid like brickwork.")],
        [k('andesite_brique', 'p', pl('rechiseled:andesite_bricks', 48), "L'andésite maçonnée", 'Andesite Bricks',
           "L'andésite n'encombre plus tes coffres : taille-la en briques et monte un mur.",
           "No more andesite clogging your chests: carve it into bricks and raise a wall.")],
        [k('obsidienne', 'p', pl('rechiseled:obsidian_bordered', 12), 'Le portail ouvragé', 'Framed Obsidian',
           "L'obsidienne aussi se taille. Encadre un passage.",
           "Obsidian can be carved too. Frame a doorway."),
         k('obsidienne_motif', 'n', pl('rechiseled:obsidian_brick_pattern', 32), 'La salle noire', 'The Black Hall',
           "Trente-deux briques d'obsidienne : une salle que les explosions ne dérangent pas.",
           "Thirty-two obsidian bricks: a room explosions cannot bother.")],
        [k('verre_clair', 'p', pl('connectedglass:clear_glass', 32), 'Le verre limpide', 'Clear Glass',
           "**Connected Glass** donne un verre dont les bords se fondent d'un bloc à l'autre. Pose une vraie baie vitrée.",
           "**Connected Glass** gives glass whose edges merge from block to block. Build a real bay window."),
         k('verre_sans_bord', 'n', pl('connectedglass:borderless_glass', 32), 'La vitre invisible', 'Borderless Glass',
           "Aucun cadre du tout : la paroi disparaît, le paysage reste.",
           "No frame at all: the wall vanishes, the view stays."),
         k('verre_teinte', 'p', pl('connectedglass:borderless_glass_blue', 16), 'La verrière bleue', 'Blue Skylight',
           "Teinte ta verrière. Les autres couleurs suivent la même recette.",
           "Tint your skylight. Other colours follow the same recipe.")],
        [k('verre_cadre', 'p', it('quark:framed_glass', 16), 'Le verre encadré', 'Framed Glass',
           "Le verre **Quark** serti d'un cadre : solide à l'œil, parfait pour un atelier.",
           "**Quark** glass in a frame: sturdy looking, perfect for a workshop.")],
    ])

# ---------------------------------------------------------------- 3. Toits, fenêtres, portes
CHARPENTE = tree(
    'charpente', 5, 'mcwroofs:oak_planks_roof', ('Le gros œuvre', 'Shell and Roof'),
    ('Toits, fenêtres, portes et escaliers de Macaw.', "Macaw's roofs, windows, doors and stairs."),
    k('plans', 'p', ('check',), 'Les plans de la maison', 'House Plans',
      "Une maison de Skyzer, c'est un toit en pente, de vraies fenêtres et des escaliers qu'on a envie de monter. Les mods de **Macaw** se fabriquent à l'établi ou à la scie à pierre.",
      "A Skyzer house means a pitched roof, real windows and stairs worth climbing. **Macaw's** mods are crafted at the table or the stonecutter.",
      icon='mcwroofs:oak_planks_roof'),
    [
        [k('toit', 'n', pl('mcwroofs:oak_planks_roof', 32), 'Le toit en pente', 'Pitched Roof',
           "Pose trente-deux tuiles de toit. Les angles se forment seuls quand deux pentes se rencontrent.",
           "Place thirty-two roof pieces. Corners form on their own where two slopes meet."),
         k('toit_pierre', 'n', pl('mcwroofs:stone_bricks_roof', 48), 'Le toit de pierre', 'Stone Roof',
           "Passe à la pierre taillée : un toit de donjon.",
           "Move on to stone bricks: a keep's roof.")],
        [k('fenetre', 'p', pl('mcwwindows:oak_window', 8), 'Les fenêtres', 'Windows',
           "Huit vraies fenêtres à croisillons.", "Eight real mullioned windows."),
         k('volets', 'p', pl('mcwwindows:oak_shutter', 8), 'Les volets', 'Shutters',
           "Des volets qui s'ouvrent de chaque côté de tes fenêtres.", "Shutters opening on both sides of your windows."),
         k('stores', 'p', it('mcwwindows:oak_blinds', 4), 'Les stores', 'Blinds',
           "Des stores à lames pour la chambre et l'atelier.", "Slatted blinds for bedroom and workshop.")],
        [k('porte', 'p', pl('mcwdoors:oak_cottage_door', 2), 'La porte de chaumière', 'Cottage Door',
           "Macaw a des dizaines de modèles. Commence par la porte de campagne.",
           "Macaw has dozens of models. Start with the country door."),
         k('porte_grange', 'p', pl('mcwdoors:oak_barn_door', 2), 'La porte de grange', 'Barn Door',
           "Large et rustique, pour l'écurie ou l'atelier.", "Wide and rustic, for stable or workshop."),
         k('herse', 'g', pl('mcwdoors:iron_portcullis', 6), 'La herse', 'Portcullis',
           "Une vraie herse de fer à l'entrée de la forteresse.",
           "A real iron portcullis at your fortress gate.")],
        [k('trappe', 'p', pl('mcwtrpdoors:oak_barrel_trapdoor', 8), 'Les trappes', 'Trapdoors',
           "Les trappes servent de couvercles, de rambardes, de volets : le couteau suisse du décor.",
           "Trapdoors make lids, rails and shutters: the decorator's multitool.")],
        [k('escalier', 'n', pl('mcwstairs:oak_loft_stairs', 12), "L'escalier de loft", 'Loft Stairs',
           "Des marches ouvertes : enfin un étage qui se mérite.", "Open steps: an upper floor worth reaching."),
         k('rambarde', 'p', pl('mcwstairs:oak_railing', 12), 'Les rambardes', 'Railings',
           "Borde l'escalier et la mezzanine.", "Edge your stairs and mezzanine."),
         k('balcon', 'p', pl('mcwstairs:stone_brick_balcony', 8), 'Le balcon', 'Balcony',
           "Un balcon de pierre sur la façade.", "A stone balcony on the facade.")],
    ])

# ---------------------------------------------------------------- 4. Dehors
DEHORS = tree(
    'dehors', 7, 'mcwlights:classic_street_lamp', ('Les abords', 'Grounds and Streets'),
    ('Allées, ponts, clôtures, lampadaires et fêtes.', 'Paths, bridges, fences, street lamps and holidays.'),
    k('abords', 'p', ('check',), 'Devant la porte', 'Beyond the Door',
      "Une base n'est pas finie tant qu'on s'enfonce dans la boue pour y entrer. Trace des allées, éclaire-les, franchis la rivière.",
      "A base is not finished while you wade through mud to reach it. Lay paths, light them, cross the river.",
      icon='mcwpaths:andesite_flagstone'),
    [
        [k('dalles', 'p', pl('mcwpaths:andesite_flagstone', 48), 'Les dalles', 'Flagstones',
           "La scie à pierre donne les pavages Macaw. Quarante-huit dalles pour la cour.",
           "The stonecutter makes Macaw's paving. Forty-eight flags for the yard."),
         k('allee', 'p', pl('mcwpaths:andesite_strewn_rocky_path', 32), "L'allée de cailloux", 'Rocky Path',
           "Un sentier de pierres semées dans l'herbe.", "A trail of stones strewn in the grass.")],
        [k('pont_bois', 'n', pl('mcwbridges:oak_log_bridge_middle', 16), 'Le pont de bois', 'Log Bridge',
           "Seize travées de pont : la rivière n'arrête plus personne.", "Sixteen bridge spans: the river stops no one."),
         k('pont_pierre', 'n', pl('mcwbridges:stone_brick_bridge', 24), 'Le pont de pierre', 'Stone Bridge',
           "Le grand ouvrage, comme les viaducs des Comptoirs.", "The great work, like the viaducts of the Trading Posts.")],
        [k('cloture', 'p', pl('mcwfences:oak_picket_fence', 24), 'La clôture', 'Picket Fence',
           "Enclos le potager.", "Fence in the kitchen garden."),
         k('portail_metal', 'n', pl('mcwfences:majestic_metal_fence_gate', 2), 'Le grand portail', 'Grand Gate',
           "Un portail de fer forgé à l'entrée du domaine.", "A wrought iron gate at the entrance of your domain.")],
        [k('lampadaire', 'n', pl('mcwlights:classic_street_lamp', 6), 'Les lampadaires', 'Street Lamps',
           "Six lampadaires le long de l'allée : les monstres aiment moins la rue éclairée.",
           "Six lamps along the way: monsters like a lit street far less."),
         k('torche_tiki', 'p', pl('mcwlights:oak_tiki_torch', 8), 'Les torches hautes', 'Tiki Torches',
           "Pour la plage ou le campement.", "For the beach or the camp."),
         k('lustre', 'p', pl('mcwlights:golden_chandelier', 3), 'Les lustres', 'Chandeliers',
           "Trois lustres dorés dans la grande salle.", "Three golden chandeliers in the great hall.")],
        [k('citrouille', 'p', pl('mcwholidays:carved_evil_pumpkin', 4), 'La nuit des masques', 'Night of Masks',
           "**Macaw's Holidays** : citrouilles, toiles et chauves-souris pour la saison sombre.",
           "**Macaw's Holidays**: pumpkins, cobwebs and bats for the dark season.")],
    ])

# ---------------------------------------------------------------- 5. Les meubles
MEUBLES = tree(
    'meubles', 9, 'mcwfurnitures:oak_chair', ('Les meubles', 'Furniture'),
    ("De quoi s'asseoir, ranger et recevoir.", 'Somewhere to sit, store and welcome.'),
    k('etabli_meubles', 'n', it('refurbished_furniture:workbench'), "L'atelier de meubles", 'Furniture Workbench',
      "Deux écoles : **Macaw** se fabrique à l'établi ordinaire, **Refurbished Furniture** à son propre atelier (scie à pierre, fer, redstone). Cet atelier puise aussi dans les coffres voisins.",
      "Two schools: **Macaw** is crafted at a normal table, **Refurbished Furniture** at its own workbench (stonecutter, iron, redstone). That bench also draws from neighbouring chests."),
    [
        [k('chaise', 'p', pl('mcwfurnitures:oak_chair', 4), 'Quatre chaises', 'Four Chairs',
           "De quoi recevoir ton équipage.", "Enough to seat your crew."),
         k('table', 'p', pl('mcwfurnitures:oak_table', 4), 'La grande table', 'Long Table',
           "Les tables voisines se raccordent en une seule.", "Neighbouring tables join into one.")],
        [k('bureau', 'p', pl('mcwfurnitures:oak_desk', 2), 'Le bureau', 'Desk',
           "Un coin pour tes plans.", "A corner for your plans."),
         k('armoire', 'p', pl('mcwfurnitures:oak_wardrobe', 2), "L'armoire", 'Wardrobe',
           "Des meubles qui rangent vraiment : ouvre-les.", "Furniture that really stores: open it.")],
        [k('cuisine_bois', 'p', pl('mcwfurnitures:oak_kitchen_cabinet', 4), 'Les placards', 'Cabinets',
           "La base d'une cuisine de campagne.", "The base of a country kitchen."),
         k('evier_bois', 'p', pl('mcwfurnitures:oak_kitchen_sink', 1), "L'évier de campagne", 'Country Sink',
           "Termine le plan de travail.", "Finish the counter.")],
        [k('chaise_rf', 'p', pl('refurbished_furniture:oak_chair', 4), 'Chaises de salle', 'Dining Chairs',
           "Les chaises de Refurbished se fabriquent à l'atelier, dans la catégorie générale.",
           "Refurbished chairs are built at the workbench, under the general category."),
         k('sofa', 'p', pl('refurbished_furniture:red_sofa', 3), 'Le sofa rouge', 'Red Sofa',
           "Un sofa modulable.", "A modular sofa."),
         k('lampe', 'p', it('refurbished_furniture:white_lamp', 2), 'Les lampes', 'Lamps',
           "Des lampes de chevet. Elles attendent le courant : voir « La maison branchée ».",
           "Bedside lamps. They wait for power: see “The Wired House”.")],
        [k('tiroirs', 'p', pl('refurbished_furniture:oak_drawer', 4), 'Les commodes', 'Drawers',
           "Des commodes à tiroirs.", "Chests of drawers.")],
        [k('bain', 'p', pl('refurbished_furniture:white_bath', 1), 'La baignoire', 'Bathtub',
           "La salle de bain commence. La baignoire donne de l'eau.", "The bathroom begins. The bath holds water."),
         k('toilettes', 'p', pl('refurbished_furniture:white_toilet', 1), 'Le petit coin', 'The Small Room',
           "Même les héros en ont besoin.", "Even heroes need one.")],
    ])

# ---------------------------------------------------------------- 6. La maison branchée
LOGIS = tree(
    'logis', 11, 'refurbished_furniture:television', ('La maison branchée', 'The Wired House'),
    ('Courant, cuisine, courrier et écrans.', 'Power, kitchen, mail and screens.'),
    k('generateur', 'n', [it('refurbished_furniture:light_electricity_generator'), it('refurbished_furniture:wrench')],
      'Le groupe électrogène', 'The Generator',
      "Un générateur brûle du combustible ; la **clé** de Refurbished le relie aux appareils, lien par lien. C'est le courant de toute la maison.",
      "A generator burns fuel; the Refurbished **wrench** links it to appliances, one wire at a time. That is the whole house's power."),
    [
        [k('inter', 'p', [it('refurbished_furniture:light_lightswitch'), pl('refurbished_furniture:light_ceiling_light', 4)],
           'Le plafonnier', 'Ceiling Light',
           "Relie interrupteur et plafonniers au réseau avec la clé : la lumière d'un geste.",
           "Wire a switch and ceiling lights with the wrench: light at a flick.")],
        [k('frigo', 'n', it('refurbished_furniture:light_fridge'), 'Le réfrigérateur', 'Fridge',
           "Il range les vivres. Son compartiment congélateur fige certains liquides.",
           "It stores food. Its freezer compartment turns some liquids solid."),
         k('cuisiniere', 'p', it('refurbished_furniture:light_stove'), 'La cuisinière', 'Stove',
           "Elle cuit au four des plats comme les pizzas du mod.", "It bakes dishes such as the mod's pizzas.")],
        [k('planche', 'p', [it('refurbished_furniture:oak_cutting_board'), it('refurbished_furniture:knife')], 'La planche', 'Cutting Board',
           "Pose un aliment sur la planche et tranche-le au couteau : pain en tranches, fromage...",
           "Put food on the board and slice it with the knife: sliced bread, cheese..."),
         k('poele', 'p', [it('refurbished_furniture:frying_pan'), it('refurbished_furniture:spatula')], 'La poêle', 'Frying Pan',
           "Poêle sur le feu, spatule en main.", "Pan on the heat, spatula in hand.")],
        [k('boite_lettres', 'n', [it('refurbished_furniture:post_box'), it('refurbished_furniture:oak_mail_box', 2)], 'La poste', 'The Post',
           "Nomme ta boîte aux lettres. La boîte postale envoie des colis à la boîte d'un autre joueur (cherche-le avec @).",
           "Name your mailbox. The post box sends packages to another player's mailbox (search with @)."),
         k('sonnette', 'p', [it('refurbished_furniture:doorbell'), it('refurbished_furniture:door_mat')], 'La sonnette', 'Doorbell',
           "Une sonnette et un paillasson : on entre poliment, désormais.", "A doorbell and a mat: people knock now.")],
        [k('tele', 'p', pl('refurbished_furniture:television', 1), 'La télévision', 'Television',
           "Des chaînes pour les soirs de pluie. Branche-la.", "Channels for rainy nights. Plug it in."),
         k('ordinateur', 'g', it('refurbished_furniture:computer'), "L'ordinateur", 'Computer',
           "Son application **Smart Home** allume et éteint les appareils du même réseau. Renomme-les à l'enclume avant de les poser pour t'y retrouver.",
           "Its **Smart Home** app switches devices on the same network. Rename them on an anvil before placing to tell them apart.")],
        [k('recyclage', 'p', it('refurbished_furniture:recycle_bin'), 'La broyeuse', 'Recycle Bin',
           "Alimentée, elle détruit ce dont tu ne veux plus et te rend un peu d'expérience.",
           "Once powered, it destroys what you no longer want and gives back a little experience.")],
    ])

# ---------------------------------------------------------------- 7. Le camouflage
CAMOUFLAGE = tree(
    'camouflage', 13, 'framedblocks:framed_slope', ('Le camouflage', 'Camouflage'),
    ("Des formes impossibles habillées de n'importe quel bloc.", 'Impossible shapes dressed as any block.'),
    k('cube_cadre', 'n', it('framedblocks:framed_cube', 16), 'Le cadre nu', 'The Bare Frame',
      "Planches et bâtons donnent le **bloc encadré**. Clic droit avec un autre bloc : il en prend l'apparence. Tout FramedBlocks part de là.",
      "Planks and sticks give the **framed block**. Right-click it with another block and it takes that look. All of FramedBlocks starts here."),
    [
        [k('scie_cadre', 'n', it('framedblocks:framing_saw'), 'La scie à cadres', 'Framing Saw',
           "Un établi qui découpe tes cadres en pentes, panneaux, coins, piliers.",
           "A bench that cuts frames into slopes, panels, corners and pillars."),
         k('pentes', 'p', pl('framedblocks:framed_slope', 24), 'Les pentes', 'Slopes',
           "Vingt-quatre pentes habillées : des toits dans n'importe quelle matière.", "Twenty-four dressed slopes: roofs in any material."),
         k('scie_electrique', 'g', it('framedblocks:powered_framing_saw'), 'La scie électrique', 'Powered Saw',
           "Alimentée en énergie, elle découpe toute seule la forme choisie.", "Given energy, it cuts the chosen shape on its own.")],
        [k('marteau', 'p', it('framedblocks:framed_hammer'), 'Le marteau', 'Framed Hammer',
           "Il retire le camouflage et ajuste les blocs encadrés.", "It removes camouflage and adjusts framed blocks."),
         k('cle_cadre', 'p', it('framedblocks:framed_wrench'), 'La clé à cadres', 'Framed Wrench',
           "Elle fait pivoter la texture posée sur un cadre.", "It rotates the texture applied to a frame.")],
        [k('coffre_secret', 'n', it('framedblocks:framed_secret_storage'), 'La cachette', 'Secret Storage',
           "Un coffre qui ressemble au mur. Nul besoin d'en dire plus.", "A chest that looks like the wall. Say no more."),
         k('porte_cachee', 'p', pl('framedblocks:framed_door', 2), 'La porte dérobée', 'Hidden Door',
           "Habillée comme le mur voisin, elle disparaît.", "Dressed like the wall, it disappears."),
         k('vitre_sans_tain', 'p', it('framedblocks:framed_one_way_window', 4), 'La vitre sans tain', 'One-way Window',
           "La clé choisit la face qui laisse voir.", "The wrench picks the see-through side.")],
        [k('panneau_zinc', 'p', pl('create:copycat_panel', 16), 'Le panneau imitateur', 'Copycat Panel',
           "Un lingot de zinc à la scie à pierre : les **copycats** de Create imitent le bloc qu'on leur présente.",
           "A zinc ingot at the stonecutter: Create's **copycats** mimic whatever block you show them.", after='')],
        [k('copie_bloc', 'p', pl('create_connected:copycat_block', 16), 'Le bloc imitateur', 'Copycat Block',
           "**Create: Connected** complète la famille, à commencer par le bloc plein.",
           "**Create: Connected** completes the family, starting with the full block."),
         k('copie_escalier', 'p', pl('create_connected:copycat_stairs', 16), "L'escalier imitateur", 'Copycat Stairs',
           "Des escaliers dans les matières qui n'en ont pas.", "Stairs in materials that have none.")],
    ])

# ---------------------------------------------------------------- 8. La décoration vivante
DECO = tree(
    'deco', 15, 'supplementaries:jar', ('Les petits détails', 'Little Details'),
    ('Ce qui fait qu’un lieu semble habité.', 'What makes a place feel lived in.'),
    k('details', 'p', ('check',), "L'âme d'un lieu", "A Place's Soul",
      "Les murs sont montés. Reste le plus long : les bocaux, les drapeaux, la lumière, ce qui raconte qui habite ici.",
      "The walls are up. The longest part remains: jars, flags, light, whatever tells who lives here.",
      icon='supplementaries:item_shelf'),
    [
        [k('bocal_deco', 'p', it('supplementaries:jar', 4), 'Les bocaux', 'Jars',
           "Un bocal garde bouteilles, seaux, biscuits, et même de petites créatures.", "A jar holds bottles, buckets, cookies and even tiny creatures."),
         k('etagere', 'p', pl('supplementaries:item_shelf', 6), 'Les étagères', 'Shelves',
           "Pose un objet dessus : il reste en vue.", "Put an item on it and it stays on show.")],
        [k('colombage', 'n', pl('supplementaries:timber_frame', 32), 'Le colombage', 'Timber Frame',
           "Une ossature de bois dans laquelle on insère n'importe quel bloc plein.", "A wooden frame you can fill with any full block.")],
        [k('applique', 'p', pl('supplementaries:sconce', 8), 'Les appliques', 'Sconces',
           "Des torchères murales.", "Wall-mounted torches."),
         k('girouette', 'p', [it('supplementaries:wind_vane'), it('supplementaries:clock_block')], 'Girouette et horloge', 'Vane and Clock',
           "La girouette réagit à la météo ; l'horloge donne l'heure à toute la place.", "The vane reacts to weather; the clock gives the whole square the time.")],
        [k('corde', 'p', [it('supplementaries:rope', 16), it('supplementaries:sack')], 'La corde de lin', 'Flax Rope',
           "Le **lin** pousse à l'état sauvage. Il donne la corde, et le sac, lourd à porter à plusieurs.",
           "**Flax** grows wild. It gives rope, and the sack, heavy when you carry several."),
         k('fanions', 'p', pl('supplementaries:flag_red', 4), 'Les étendards', 'Flags',
           "Fais flotter tes couleurs.", "Fly your colours."),
         k('canon', 'g', [it('supplementaries:cannon'), it('supplementaries:cannonball', 8)], 'Le canon', 'Cannon',
           "Il peut tirer n'importe quoi. La décoration la plus bruyante du pack.", "It can shoot anything. The loudest decoration in the pack.")],
        [k('tuiles', 'p', pl('quark:blue_shingles', 24), 'Les bardeaux', 'Shingles',
           "La terre cuite de **Quark** devient des bardeaux de couleur.", "**Quark** turns terracotta into coloured shingles."),
         k('lanterne_papier', 'p', pl('quark:paper_lantern', 8), 'Les lampions', 'Paper Lanterns',
           "Une lumière douce pour les fêtes.", "A soft light for festivals.")],
        [k('illuminant', 'n', pl('simplylight:illuminant_block', 16), 'La lumière nette', 'Clean Light',
           "**Simply Light** : un bloc lumineux sobre, qu'on peut piloter à la redstone.", "**Simply Light**: a plain glowing block that redstone can drive."),
         k('lampadaire_sl', 'p', pl('simplylight:lamp_post', 4), 'Les réverbères', 'Lamp Posts',
           "Des réverbères modernes.", "Modern lamp posts.")],
        [k('ardoise', 'p', pl('blocksyouneed_luna:slate_bricks', 48), "Les briques d'ardoise", 'Slate Bricks',
           "**Blocks You Need** ajoute roches et appareillages. L'ardoise s'obtient en cuisant du schiste au haut fourneau.",
           "**Blocks You Need** adds rocks and bonds. Slate comes from blasting shale."),
         k('tuyauterie', 'p', pl('blocksyouneed_luna:copper_pipe', 12), 'La tuyauterie', 'Pipework',
           "De la tuyauterie de cuivre purement décorative, pour un air de machinerie.", "Purely decorative copper pipes, for a machine-room air.")],
    ])

# ---------------------------------------------------------------- 9. Le rangement
RANGEMENT = tree(
    'rangement', 17, 'sophisticatedstorage:iron_chest', ('Le grand rangement', 'Grand Storage'),
    ('Coffres à paliers, améliorations et entrepôt relié.', 'Tiered chests, upgrades and a linked warehouse.'),
    k('tonneau', 'p', [it('sophisticatedstorage:barrel'), it('sophisticatedstorage:chest')], 'Le premier coffre', 'First Storage',
      "Les coffres et tonneaux de **Sophisticated Storage** se renforcent par paliers et reçoivent des améliorations. C'est ton futur entrepôt.",
      "**Sophisticated Storage** chests and barrels upgrade in tiers and take upgrades. This is your future warehouse."),
    [
        [k('cuivre', 'p', it('sophisticatedstorage:copper_chest'), 'Le coffre de cuivre', 'Copper Chest',
           "Premier palier : plus de cases.", "First tier: more slots."),
         k('fer', 'n', it('sophisticatedstorage:iron_chest'), 'Le coffre de fer', 'Iron Chest',
           "Des cases et des emplacements d'amélioration en plus.", "More slots and more upgrade slots."),
         k('diamant', 'n', it('sophisticatedstorage:diamond_chest'), 'Le coffre de diamant', 'Diamond Chest',
           "Le palier des vraies collections.", "The tier for real collections."),
         k('netherite', 'g', it('sophisticatedstorage:netherite_chest'), 'Le coffre de netherite', 'Netherite Chest',
           "Le dernier palier : un coffre de diamant et un lingot de netherite.", "The final tier: a diamond chest and a netherite ingot.")],
        [k('base_amelio', 'p', it('sophisticatedstorage:upgrade_base'), 'La carte vierge', 'Upgrade Base',
           "Le support de toutes les améliorations.", "The blank behind every upgrade."),
         k('pile', 'n', it('sophisticatedstorage:stack_upgrade_tier_1'), 'Les grosses piles', 'Stack Upgrade',
           "Deux fois plus d'objets par case. Les paliers suivants multiplient bien davantage.", "Twice as many items per slot. Higher tiers multiply far more."),
         k('compacteur', 'p', it('sophisticatedstorage:compacting_upgrade'), 'Le compacteur', 'Compacting',
           "Il transforme tout seul pépites et lingots en blocs.", "It turns nuggets and ingots into blocks by itself."),
         k('aimant', 'n', it('sophisticatedstorage:magnet_upgrade'), "L'aimant", 'Magnet',
           "Le coffre attire les objets tombés à portée : idéal au pied d'une ferme.", "The chest pulls in dropped items: ideal beside a farm.")],
        [k('filtre', 'p', it('sophisticatedstorage:filter_upgrade'), 'Le filtre', 'Filter',
           "Il choisit ce qui entre et sort par les tuyaux.", "It chooses what pipes may put in or take out."),
         k('fonderie', 'n', it('sophisticatedstorage:smelting_upgrade'), 'Le coffre fondeur', 'Smelting Upgrade',
           "Un four dans un onglet du coffre.", "A furnace in a chest tab.")],
        [k('outil', 'p', it('sophisticatedstorage:storage_tool'), "L'outil de rangement", 'Storage Tool',
           "Il relie, verrouille et masque les compteurs des rangements.", "It links, locks and hides counters on storages."),
         k('controleur', 'g', it('sophisticatedstorage:controller'), 'Le contrôleur', 'Storage Controller',
           "Posé au contact de tes coffres, il range et dessert tout le groupe d'un seul point.", "Touching your chests, it deposits into and serves the whole group from one point."),
         k('liaison', 'p', it('sophisticatedstorage:storage_link'), 'La liaison à distance', 'Storage Link',
           "Il rattache au contrôleur un groupe séparé.", "It attaches a separate group to the controller."),
         k('ports', 'p', [it('sophisticatedstorage:storage_input'), it('sophisticatedstorage:storage_output')], 'Entrées et sorties', 'Inputs and Outputs',
           "Des bouches pour que les machines remplissent et vident l'entrepôt.", "Ports for machines to fill and empty the warehouse.")],
        [k('limite', 'p', it('sophisticatedstorage:limited_barrel_1'), 'Le tonneau unique', 'Limited Barrel',
           "Une seule case, mais profonde, et son contenu affiché en façade.", "One deep slot, with its content shown on the front.")],
        [k('ruban', 'n', it('sophisticatedstorage:packing_tape'), "Le ruban d'emballage", 'Packing Tape',
           "Il permet de déménager un rangement plein sans le vider.", "Move a full storage without emptying it."),
         k('peinture', 'p', [it('sophisticatedstorage:paintbrush'), it('sophisticatedstorage:decoration_table')], 'Repeindre', 'Repaint',
           "La table de décoration et le pinceau habillent tes rangements.", "The decoration table and brush restyle your storages.")],
    ])

# ---------------------------------------------------------------- 10. Les sacs
SACS = tree(
    'sacs', 19, 'sophisticatedbackpacks:backpack', ('Les sacs à dos', 'Backpacks'),
    ('Un coffre qui marche avec toi.', 'A chest that walks with you.'),
    k('sac', 'n', it('sophisticatedbackpacks:backpack'), 'Le sac à dos', 'Backpack',
      "Cuir, fil et un coffre. Posable comme un bloc, portable dans le dos, et évolutif comme tes coffres.",
      "Leather, string and a chest. Place it as a block or wear it, and upgrade it like your chests."),
    [
        [k('sac_cuivre', 'p', it('sophisticatedbackpacks:copper_backpack'), 'Le sac de cuivre', 'Copper Backpack',
           "Le premier renfort.", "The first reinforcement."),
         k('sac_fer', 'p', it('sophisticatedbackpacks:iron_backpack'), 'Le sac de fer', 'Iron Backpack',
           "Plus de cases, plus d'améliorations.", "More slots, more upgrades."),
         k('sac_diamant', 'n', it('sophisticatedbackpacks:diamond_backpack'), 'Le sac de diamant', 'Diamond Backpack',
           "Le coffre d'un explorateur.", "An explorer's vault."),
         k('sac_netherite', 'f', it('sophisticatedbackpacks:netherite_backpack'), 'Le sac de netherite', 'Netherite Backpack',
           "À la table de forge. Le plus grand sac qui soit.", "At the smithing table. The largest bag there is.")],
        [k('ramasse', 'p', it('sophisticatedbackpacks:pickup_upgrade'), 'Le ramasseur', 'Pickup',
           "Ce que tu ramasses file droit dans le sac.", "What you pick up goes straight into the bag."),
         k('aimant_sac', 'n', it('sophisticatedbackpacks:magnet_upgrade'), "L'aimant", 'Magnet',
           "Les butins viennent à toi.", "Loot comes to you.")],
        [k('outils_auto', 'p', it('sophisticatedbackpacks:tool_swapper_upgrade'), "Le porte-outils", 'Tool Swapper',
           "Il met en main l'outil adapté au bloc que tu frappes.", "It puts the right tool in your hand for the block you hit."),
         k('couchage', 'p', it('sophisticatedbackpacks:sleeping_upgrade'), 'Le duvet', 'Sleeping Bag',
           "Un duvet à dérouler au sol : on dort sans transporter de lit.", "A sleeping bag to lay on the ground: sleep without carrying a bed."),
         k('eternel', 'g', it('sophisticatedbackpacks:everlasting_upgrade'), "L'indestructible", 'Everlasting',
           "Le sac ne peut plus être détruit.", "The backpack can no longer be destroyed.")],
        [k('citerne', 'p', it('sophisticatedbackpacks:tank_upgrade'), 'La gourde géante', 'Tank Upgrade',
           "Une partie du sac devient réservoir de fluide.", "Part of the bag becomes a fluid tank."),
         k('pile_sac', 'p', it('sophisticatedbackpacks:battery_upgrade'), 'La batterie', 'Battery Upgrade',
           "Une réserve d'énergie dans le dos.", "An energy reserve on your back.")],
        [k('reappro', 'p', it('sophisticatedbackpacks:restock_upgrade'), 'Le réapprovisionneur', 'Restock',
           "Accroupi + clic droit sur un coffre : le sac se réapprovisionne.", "Sneak + right-click a chest: the bag restocks from it."),
         k('poupees', 'n', it('sophisticatedbackpacks:inception_upgrade'), 'Les poupées russes', 'Inception',
           "Des sacs dans le sac.", "Backpacks inside the backpack.")],
    ])

# ---------------------------------------------------------------- 11. Les outils de bâtisseur
OUTILS = tree(
    'outils', 21, 'constructionwand:iron_wand', ('Outils de bâtisseur', "Builder's Tools"),
    ('Poser vite, juste, et défaire ses erreurs.', 'Place fast, place right, undo mistakes.'),
    k('baguette', 'n', it('constructionwand:stone_wand'), 'La première baguette', 'First Wand',
      "Elle prolonge d'un coup la face que tu vises, avec les blocs de ton inventaire. La molette, touche maintenue, change l'orientation, et un geste raté s'annule : l'infobulle donne les touches.",
      "It extends the face you aim at in one go, using blocks from your inventory. Hold the key and scroll to change the restriction, and a mistake can be undone: the tooltip lists the keys."),
    [
        [k('baguette_fer', 'p', it('constructionwand:iron_wand'), 'La baguette de fer', 'Iron Wand',
           "Davantage de blocs par geste.", "More blocks per use."),
         k('noyau_ange', 'n', it('constructionwand:core_angel'), "Le noyau d'ange", 'Angel Core',
           "Combiné à la baguette, il pose derrière les blocs et en plein vide.", "Crafted onto the wand, it places behind blocks and in mid air."),
         k('baguette_infinie', 'f', it('constructionwand:infinity_wand'), 'L’infinie', 'Infinity Wand',
           "Elle ne s'use jamais.", "It never wears out.")],
        [k('gadget', 'g', it('buildinggadgets2:gadget_building'), 'Le gadget bâtisseur', 'Building Gadget',
           "Il consomme de l'énergie (FE) : recharge-le dans un chargeur d'un mod technique. **Accroupi + clic droit** choisit le bloc, la touche **G** le mode.",
           "It runs on energy (FE): charge it in a tech mod's charger. **Sneak + right-click** picks the block, **G** picks the mode."),
         k('echangeur', 'n', it('buildinggadgets2:gadget_exchanging'), "L'échangeur", 'Exchanging Gadget',
           "Il remplace des blocs posés par d'autres : refaire un sol sans le casser.", "It swaps placed blocks for others: redo a floor without breaking it."),
         k('copieur', 'g', it('buildinggadgets2:gadget_copy_paste'), 'Le copieur', 'Copy-Paste Gadget',
           "Marque deux coins, copie, colle : une tour en vaut quatre.", "Mark two corners, copy, paste: one tower makes four."),
         k('gestionnaire', 'p', it('buildinggadgets2:template_manager'), 'Les modèles', 'Template Manager',
           "Gadget copieur en haut, papier en bas : ta construction devient un modèle à garder ou partager.",
           "Copy-paste gadget on top, paper below: your build becomes a template to keep or share.")],
        [k('demenageur', 'n', it('buildinggadgets2:gadget_cut_paste'), 'Le déménageur', 'Cut-Paste Gadget',
           "Il découpe une structure et la reconstruit ailleurs.", "It cuts a structure and rebuilds it elsewhere.")],
        [k('truelle', 'p', it('quark:trowel'), 'La truelle', 'Trowel',
           "Elle pose au hasard un bloc de ta barre d'action : des murs patinés sans effort.", "It places a random block from your hotbar: weathered walls made easy."),
         k('abaque', 'p', it('quark:abacus'), "L'abaque", 'Abacus',
           "Il compte la distance entre deux blocs (jusqu'à 48).", "It counts the distance between two blocks (up to 48)."),
         k('cle_supp', 'p', it('supplementaries:wrench'), 'La clé à molette', 'Wrench',
           "Elle fait pivoter les blocs mal orientés.", "It rotates misplaced blocks.")],
    ])

CHAPTERS = [ETABLIS, CISEAU, CHARPENTE, DEHORS, MEUBLES, LOGIS, CAMOUFLAGE, DECO, RANGEMENT, SACS, OUTILS]
