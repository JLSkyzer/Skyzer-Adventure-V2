from fiche import chapter, quest as q

# brûleur : capture d'un Blaze ; gabarit de netherite : butin des bastions
SOURCES = ['create:blaze_burner', 'minecraft:netherite_upgrade_smithing_template']


def c(name):
    return 'create:' + name


def it(name, n=1):
    return ('item', name if ':' in name else c(name), n)


ROUAGES = [
    q('cr_alliage', '', 'n', it('andesite_alloy', 16), ("L'alliage d'andésite", 'Andesite Alloy'),
      ("Tout Create commence ici : andésite et pépites de fer (ou de zinc) donnent l'**alliage d'andésite**. Les premiers Skyzer en faisaient leurs outils de fortune.",
       "All of Create starts here: andesite and iron (or zinc) nuggets give **andesite alloy**. The first Skyzer built their makeshift tools from it.")),
    q('cr_arbre', 'cr_alliage', 'p', it('shaft', 16), ("Des arbres de transmission", 'Shafts'),
      ("L'arbre transporte la rotation d'une machine à l'autre. Tu en auras besoin partout.",
       "A shaft carries rotation from one machine to the next. You will need them everywhere.")),
    q('cr_engrenage', 'cr_arbre', 'p', [it('cogwheel', 8), it('large_cogwheel', 4)], ("Petits et grands engrenages", 'Cogwheels'),
      ("Un petit engrenage contre un grand change la vitesse : du petit vers le grand elle est divisée par deux, dans l'autre sens elle double.",
       "A small cog against a large one changes speed: small to large halves it, large to small doubles it.")),
    q('cr_carter', 'cr_alliage', 'n', it('andesite_casing', 8), ("Le carter d'andésite", 'Andesite Casing'),
      ("Clic droit avec l'alliage sur une bûche **écorcée**. Le carter est le châssis de presque toutes les premières machines.",
       "Right-click a **stripped** log with the alloy. The casing is the frame of nearly every early machine.")),
    q('cr_roue', 'cr_arbre', 'n', it('water_wheel', 4), ("La roue à eau", 'Water Wheel'),
      ("Ta première énergie : de l'eau qui coule contre la roue la fait tourner, sans carburant. Aligne-en plusieurs sur le même arbre.",
       "Your first power: flowing water turns the wheel, no fuel needed. Line several up on one shaft.")),
    q('cr_grande_roue', 'cr_roue', 'p', it('large_water_wheel'), ("La grande roue", 'Large Water Wheel'),
      ("Plus lente mais bien plus puissante : elle supporte davantage de machines à la fois.",
       "Slower but far stronger: it can drive many more machines at once.")),
    q('cr_manivelle', 'cr_arbre', 'p', it('hand_crank'), ("La manivelle", 'Hand Crank'),
      ("Quand l'eau manque, on tourne à la main. Fatigant, mais parfait pour un premier essai.",
       "No water? Turn it by hand. Tiring, but perfect for a first test.")),
    q('cr_moulin', 'cr_carter', 'n', [it('windmill_bearing'), it('white_sail', 8)], ("Le moulin à vent", 'Windmill'),
      ("Pose des voiles sur un palier de moulin, colle-les, puis clic droit pour l'assembler. Plus il y a de voiles, plus il tourne vite.",
       "Put sails on a windmill bearing, glue them, then right-click to assemble. More sails, more speed.")),
    q('cr_cle', 'cr_engrenage cr_carter', 'p', it('wrench'), ("La clé", 'Wrench'),
      ("Elle pivote les machines et les démonte d'un accroupi + clic. Indispensable avant de construire grand.",
       "It rotates machines and picks them up with sneak + click. Essential before building big.")),
    q('cr_lunettes', 'cr_cle', 'p', it('goggles'), ("Les lunettes d'ingénieur", "Engineer's Goggles"),
      ("Portées sur la tête, elles montrent la vitesse et la **contrainte** du réseau : c'est elle qui bloque tout quand elle dépasse la capacité.",
       "Worn on your head, they show speed and **stress**: when stress exceeds capacity, everything stops.")),
    q('cr_boite', 'cr_engrenage cr_carter', 'p', it('gearbox'), ("La boîte de renvoi", 'Gearbox'),
      ("Elle fait tourner la rotation à angle droit et alimente plusieurs axes.",
       "It turns rotation around corners and feeds several axes.")),
    q('cr_embrayage', 'cr_boite', 'p', [it('clutch'), it('gearshift')], ("Couper et inverser", 'Stop and Reverse'),
      ("Sous signal de redstone, l'embrayage coupe la transmission et l'inverseur change de sens.",
       "With a redstone signal, the clutch cuts power and the gearshift reverses it.")),
    q('cr_chaine', 'cr_boite', 'p', it('encased_chain_drive', 2), ("La transmission à chaîne", 'Chain Drive'),
      ("Pour porter la rotation le long d'un mur, sans enchaîner les engrenages.",
       "Carry rotation along a wall without long cog trains.")),
    q('cr_mesures', 'cr_lunettes', 'n', [it('speedometer'), it('stressometer')], ("Les cadrans", 'Gauges'),
      ("Vitesse et contrainte affichées en permanence, lisibles aussi par un comparateur : de quoi protéger une usine de la surcharge.",
       "Speed and stress on display, readable by a comparator: protect your factory from overload.")),
]

ATELIER = [
    q('cr_atelier', 'cr_carter cr_arbre', 'p', ('check',), ("L'atelier", 'The Workshop'),
      ('Tu sais produire de la rotation : fais-la travailler. Broyer, transporter, presser, creuser : choisis ta branche.',
       'You can make rotation: now put it to work. Grind, move, press, dig: pick your branch.'), icon=c('andesite_casing')),
    q('cr_meule', 'cr_engrenage cr_carter cr_atelier', 'n', it('millstone'), ("La meule", 'Millstone'),
      ("Première machine de traitement : elle broie le blé, les fleurs, le gravier. Jette les objets dedans et alimente-la par le bas ou le côté.",
       "Your first processing machine: it grinds wheat, flowers, gravel. Drop items in and power it.")),
    q('cr_farine', 'cr_meule', 'p', [it('wheat_flour', 8), it('dough', 8)], ("Farine et pâte", 'Flour and Dough'),
      ("La meule donne la farine ; avec de l'eau, elle devient une pâte à cuire. Le pain à la chaîne commence.",
       "The millstone makes flour; add water for dough. Bread production begins.")),
    q('cr_convoyeur', 'cr_carter cr_arbre cr_atelier', 'n', [it('belt_connector', 4), it('depot')], ("Le convoyeur", 'Belts'),
      ("Relie deux arbres avec un ruban : il déplace objets et créatures. Le **dépôt** reçoit un objet à traiter.",
       "Link two shafts with a belt: it moves items and mobs. A **depot** holds one item to process.")),
    q('cr_entonnoir', 'cr_convoyeur', 'p', [it('andesite_funnel', 2), it('chute', 2)], ("Entonnoirs et goulottes", 'Funnels and Chutes'),
      ("L'entonnoir fait entrer et sortir les objets des coffres ; la goulotte les fait tomber d'un étage à l'autre.",
       "Funnels move items in and out of chests; chutes drop them between floors.")),
    q('cr_presse', 'cr_carter cr_arbre cr_atelier', 'g', it('mechanical_press'), ("La presse mécanique", 'Mechanical Press'),
      ("La machine qui change tout. Place-la avec un bloc de vide au-dessus d'un dépôt, d'un convoyeur ou d'un bassin.",
       "The machine that changes everything. Leave one empty block below it, above a depot, belt or basin.")),
    q('cr_toles', 'cr_presse', 'n', it('iron_sheet', 16), ("Les tôles de fer", 'Iron Sheets'),
      ("La presse aplatit les lingots. Les tôles entrent dans la plupart des machines suivantes.",
       "The press flattens ingots. Sheets go into most later machines.")),
    q('cr_toles_autres', 'cr_toles', 'p', [it('copper_sheet', 8), it('golden_sheet', 4)], ("Cuivre et or en tôle", 'Copper and Gold Sheets'),
      ("Le cuivre ouvre la voie des fluides, l'or celle de l'assemblage de précision.",
       "Copper opens the way to fluids, gold to precision assembly.")),
    q('cr_bassin', 'cr_presse', 'n', it('basin'), ("Le bassin", 'Basin'),
      ("Sous la presse, il compacte (blocs, plaques) ; sous le mixeur, il mélange. Il accepte objets et fluides.",
       "Under the press it compacts; under the mixer it mixes. It takes items and fluids.")),
    q('cr_mixeur', 'cr_bassin cr_engrenage', 'g', it('mechanical_mixer'), ("Le mixeur", 'Mechanical Mixer'),
      ("Au-dessus du bassin, il réalise des alliages et des pâtes. Il lui faut une rotation assez rapide : utilise les engrenages.",
       "Above a basin it makes alloys and doughs. It needs fast rotation: use your cogs.")),
    q('cr_ventilateur', 'cr_presse', 'n', it('encased_fan'), ("Le ventilateur", 'Encased Fan'),
      ("Son souffle traite les objets selon ce qu'il traverse : **eau** pour laver, **feu** pour fumer, **lave** pour fondre, **feu des âmes** pour hanter.",
       "Its airflow processes items depending on what it passes: **water** washes, **fire** smokes, **lava** smelts, **soul fire** haunts.")),
    q('cr_scie', 'cr_toles cr_carter', 'p', it('mechanical_saw'), ("La scie", 'Mechanical Saw'),
      ("Elle débite le bois en planches et abat un arbre entier quand elle avance sur un piston ou un convoi.",
       "It cuts logs and fells whole trees when moved by a piston or contraption.")),
    q('cr_foreuse', 'cr_carter cr_atelier', 'p', it('mechanical_drill'), ("La foreuse", 'Mechanical Drill'),
      ("Montée sur un convoi, elle creuse seule. La base des mines automatiques.",
       "On a contraption it digs by itself. The base of automatic mines.")),
    q('cr_recolte', 'cr_toles cr_carter', 'p', [it('mechanical_harvester'), it('mechanical_plough')], ("Moissonner et labourer", 'Harvest and Plough'),
      ("Le moissonneur récolte et laisse la pousse ; la charrue prépare la terre. Avec un convoi, ta ferme travaille seule.",
       "The harvester reaps and replants; the plough tills. On a contraption, your farm runs itself.")),
]

LAITON = [
    q('cr_quartz_rose', 'cr_presse', 'n', it('polished_rose_quartz', 4), ("Le quartz rose", 'Rose Quartz'),
      ("Du quartz du Nether gorgé de redstone, puis poli au **papier de verre**. Le premier pas vers l'électronique des Skyzer.",
       "Nether quartz soaked in redstone, then polished with **sand paper**. The first step into Skyzer electronics.")),
    q('cr_tube', 'cr_quartz_rose cr_toles', 'n', it('electron_tube', 4), ("Le tube à électrons", 'Electron Tube'),
      ("Quartz rose poli sur une tôle de fer. Il pilote les machines intelligentes.",
       "Polished rose quartz on an iron sheet. It drives the smart machines.")),
    q('cr_bruleur', 'cr_toles', 'g', it('blaze_burner'), ("Le brûleur à Blaze", 'Blaze Burner'),
      ("Fabrique un brûleur vide, puis clic droit sur un **Blaze** dans le Nether. Nourri en combustible, il chauffe bassins et chaudières.",
       "Craft an empty burner, then right-click a **Blaze** in the Nether. Fed with fuel, it heats basins and boilers.")),
    q('cr_zinc', 'cr_alliage', 'p', it('zinc_ingot', 16), ("Le zinc", 'Zinc'),
      ("Un métal gris-vert sous la surface. Avec le cuivre, il donne le laiton.",
       "A grey-green metal underground. With copper it becomes brass.")),
    q('cr_laiton', 'cr_zinc cr_mixeur cr_bruleur', 'g', it('brass_ingot', 16), ("Le laiton", 'Brass'),
      ("Cuivre et zinc dans un bassin **chauffé**, sous le mixeur. Tu entres dans le Règne de l'Engrenage.",
       "Copper and zinc in a **heated** basin under the mixer. You enter the Reign of the Gear.")),
    q('cr_tole_laiton', 'cr_laiton', 'p', it('brass_sheet', 8), ("La tôle de laiton", 'Brass Sheet'),
      ("Un passage sous la presse. Elle sert à la main mécanique et aux filtres intelligents.",
       "One pass under the press. Used for the brass hand and smart parts.")),
    q('cr_carter_laiton', 'cr_laiton', 'n', it('brass_casing', 4), ("Le carter de laiton", 'Brass Casing'),
      ("Clic droit avec un lingot de laiton sur une bûche écorcée. Le châssis des automates.",
       "Right-click a stripped log with a brass ingot. The frame of automatons.")),
    q('cr_deployeur', 'cr_tube cr_tole_laiton cr_carter', 'g', it('deployer'), ("Le déployeur", 'Deployer'),
      ("Une main mécanique qui utilise un objet à ta place : poser, frapper, appliquer. C'est lui qui assemble.",
       "A mechanical hand that uses items for you: place, punch, apply. It does the assembling.")),
    q('cr_precision', 'cr_deployeur cr_toles_autres cr_convoyeur', 'g', it('precision_mechanism', 2), ("Le mécanisme de précision", 'Precision Mechanism'),
      ("Sur un convoyeur, une tôle d'or reçoit engrenage, grand engrenage et pépite de fer, **cinq fois de suite**. Certains essais ratent : c'est normal.",
       "On a belt, a gold sheet gets a cog, a large cog and an iron nugget, **five times over**. Some attempts fail: that is normal.")),
    q('cr_crafteur', 'cr_tube cr_carter_laiton', 'g', it('mechanical_crafter', 9), ("Les crafteurs mécaniques", 'Mechanical Crafters'),
      ("Assemblés en grille, ils fabriquent les pièces trop grandes pour un établi. Vérifie le sens des flèches avec la clé.",
       "Arranged in a grid, they craft parts too big for a table. Check the arrows with your wrench.")),
    q('cr_broyeur', 'cr_crafteur', 'f', it('crushing_wheel', 2), ("Les roues de broyage", 'Crushing Wheels'),
      ("Deux roues face à face qui tournent vers l'intérieur : elles **doublent les minerais** et réduisent la roche en poudre.",
       "Two wheels turning inward: they **double ores** and grind rock to powder.")),
    q('cr_obsidienne', 'cr_broyeur cr_bassin', 'p', it('powdered_obsidian', 4), ("L'obsidienne en poudre", 'Powdered Obsidian'),
      ("Passe de l'obsidienne dans les roues de broyage.", "Run obsidian through the crushing wheels.")),
    q('cr_plaque_robuste', 'cr_obsidienne cr_deployeur cr_bec', 'f', it('sturdy_sheet', 2), ("La plaque robuste", 'Sturdy Sheet'),
      ("La poudre pressée devient une ébauche, qu'on arrose de lave au **bec verseur** puis qu'on presse. Indispensable aux trains.",
       "Pressed powder becomes a blank, filled with lava at the **spout** and pressed. Vital for trains.")),
]

AUTOMATES = [
    q('cr_glu', 'cr_toles', 'n', it('super_glue'), ("La super-glu", 'Super Glue'),
      ("Colle les blocs entre eux avant de les mettre en mouvement. Le début des machines mobiles.",
       "Glue blocks together before moving them. The start of moving machines.")),
    q('cr_palier', 'cr_glu cr_carter', 'n', it('mechanical_bearing'), ("Le palier mécanique", 'Mechanical Bearing'),
      ("Il fait tourner tout ce qui y est collé : manèges de foreuses, moissonneuses rondes.",
       "It rotates everything glued to it: drill wheels, round harvesters.")),
    q('cr_piston', 'cr_glu cr_carter', 'n', it('mechanical_piston'), ("Le piston mécanique", 'Mechanical Piston'),
      ("Il pousse des structures entières le long de sa tige.", "It pushes whole structures along its pole.")),
    q('cr_chassis', 'cr_piston', 'p', [it('linear_chassis', 4), it('radial_chassis', 2)], ("Les châssis", 'Chassis'),
      ("Ils entraînent leurs voisins sans glu : la charpente des convois.",
       "They drag their neighbours without glue: the skeleton of contraptions.")),
    q('cr_poulie', 'cr_glu cr_carter', 'p', it('rope_pulley'), ("La poulie", 'Rope Pulley'),
      ("Descend une plate-forme : puits de mine automatique et ascenseurs de fortune.",
       "Lower a platform: automatic mine shafts and simple lifts.")),
    q('cr_portique', 'cr_glu cr_carter', 'p', it('gantry_carriage'), ("Le portique", 'Gantry'),
      ("Un chariot qui court sur un axe : imprimantes et récolteuses en surface.",
       "A carriage running along a shaft: printers and area harvesters.")),
    q('cr_wagonnet', 'cr_glu', 'p', it('cart_assembler'), ("Le convoi sur rails", 'Cart Assembler'),
      ("Il transforme un wagonnet en machine roulante.", "It turns a minecart into a rolling machine.")),
    q('cr_interface', 'cr_wagonnet cr_entonnoir', 'p', it('portable_storage_interface', 2), ("L'interface portable", 'Storage Interface'),
      ("Elle vide et remplit les coffres d'un convoi en marche.", "It loads and unloads a moving contraption.")),
    q('cr_entonnoir_laiton', 'cr_tube cr_laiton cr_entonnoir', 'n', [it('brass_funnel', 2), it('brass_tunnel', 2)], ("Le tri en laiton", 'Brass Logistics'),
      ("Entonnoirs et tunnels de laiton comptent et filtrent ce qui passe.", "Brass funnels and tunnels count and filter.")),
    q('cr_filtres', 'cr_entonnoir_laiton', 'p', [it('filter'), it('attribute_filter')], ("Les filtres", 'Filters'),
      ("Par objet, ou par **attribut** (comestible, enchanté, d'un mod donné).", "By item, or by **attribute** (food, enchanted, from a given mod).")),
    q('cr_goulotte_maline', 'cr_entonnoir_laiton cr_tole_laiton', 'p', it('smart_chute'), ("La goulotte intelligente", 'Smart Chute'),
      ("Elle ne laisse passer que ce que tu choisis, au rythme que tu choisis.", "It only lets through what you choose, at the pace you choose.")),
    q('cr_bras', 'cr_precision cr_carter_laiton cr_entonnoir_laiton', 'f', it('mechanical_arm'), ("Le bras mécanique", 'Mechanical Arm'),
      ("Il sert plusieurs machines à la fois : désigne ses entrées et sorties avant de le poser. Le cœur d'une usine.",
       "It serves several machines: pick its inputs and outputs before placing it. The heart of a factory.")),
    q('cr_observateur', 'cr_carter_laiton cr_tube cr_entonnoir_laiton', 'p', it('content_observer'), ("L'observateur de contenu", 'Content Observer'),
      ("Il émet un signal quand un objet précis passe ou dort dans un coffre.", "It signals when a given item passes or sits in a chest.")),
]

INVENTIONS = [
    q('cr_liaison', 'cr_carter cr_inventions', 'p', it('redstone_link', 2), ("La liaison sans fil", 'Redstone Link'),
      ("De la redstone à distance, réglée par une paire d'objets.", "Wireless redstone, tuned by a pair of items.")),
    q('cr_inventions', 'cr_carter', 'p', ('check',), ('Les inventions', 'Inventions'),
      ("Ce que l'atelier des Skyzer sait faire de plus malin : régler, programmer, construire à ta place.",
       'The cleverest works of the Skyzer workshop: tune, program, and build for you.'), icon=c('precision_mechanism')),
    q('cr_vitesse', 'cr_precision cr_carter_laiton cr_inventions', 'g', it('rotation_speed_controller'), ("Le régulateur de vitesse", 'Speed Controller'),
      ("Choisis la vitesse exacte d'un réseau, sans cascade d'engrenages.", "Set a network's exact speed, no cog towers.")),
    q('cr_sequence', 'cr_carter_laiton cr_tube cr_inventions', 'n', it('sequenced_gearshift'), ("L'inverseur séquentiel", 'Sequenced Gearshift'),
      ("Programme une suite de mouvements : avancer, attendre, revenir.", "Program a series of moves: go, wait, return.")),
    q('cr_schema', 'cr_carter cr_inventions', 'n', it('schematic_table'), ("La table à schémas", 'Schematic Table'),
      ("Importe un plan de construction pour l'imprimer.", "Load a building plan to print it.")),
    q('cr_canon', 'cr_schema', 'g', it('schematicannon'), ("Le canon à schémas", 'Schematicannon'),
      ("Il construit ton plan bloc par bloc, avec la poudre à canon et les matériaux fournis.", "It builds your plan block by block, fed with gunpowder and materials.")),
    q('cr_main', 'cr_precision cr_crafteur cr_inventions', 'n', it('extendo_grip'), ("La main extensible", 'Extendo Grip'),
      ("Portée bien plus longue pour construire confortablement.", "Much longer reach for comfortable building.")),
    q('cr_patates', 'cr_precision cr_crafteur cr_tuyau cr_inventions', 'n', it('potato_cannon'), ("Le canon à patates", 'Potato Cannon'),
      ("L'arme la plus sérieuse de l'atelier. Les légumes sont des munitions.", "The workshop's most serious weapon. Vegetables are ammo.")),
    q('cr_symetrie', 'cr_precision cr_crafteur cr_inventions', 'g', it('wand_of_symmetry'), ("Le bâton de symétrie", 'Staff of Symmetry'),
      ("Ce que tu poses est reproduit en miroir. Les bâtisseurs en rêvent.", "What you place is mirrored. A builder's dream.")),
]

FLUIDES = [
    q('cr_plomberie', 'cr_carter', 'p', ('check',), ('La plomberie', 'Plumbing'),
      ('Le cuivre ouvre le monde des fluides : transporter, stocker, remplir, chauffer.',
       'Copper opens the world of fluids: move, store, fill, heat.'), icon=c('copper_casing')),
    q('cr_carter_cuivre', 'cr_toles_autres cr_carter cr_plomberie', 'n', it('copper_casing', 4), ("Le carter de cuivre", 'Copper Casing'),
      ("Clic droit avec un lingot de cuivre sur une bûche écorcée.", "Right-click a stripped log with a copper ingot.")),
    q('cr_tuyau', 'cr_toles_autres cr_plomberie', 'n', [it('fluid_pipe', 8), it('mechanical_pump', 2)], ("Tuyaux et pompes", 'Pipes and Pumps'),
      ("La pompe tourne et pousse les fluides dans les tuyaux. La clé change son sens.", "The pump pushes fluids through pipes. The wrench flips it.")),
    q('cr_cuve', 'cr_tuyau', 'n', it('fluid_tank', 4), ("La cuve", 'Fluid Tank'),
      ("Empile-les : une seule grande cuve, qui devient aussi une chaudière.", "Stack them: one big tank, which can also be a boiler.")),
    q('cr_evier', 'cr_carter_cuivre cr_tuyau', 'p', it('item_drain'), ("Le collecteur", 'Item Drain'),
      ("Il vide seaux et bouteilles qui passent dessus.", "It empties buckets and bottles that cross it.")),
    q('cr_bec', 'cr_carter_cuivre', 'g', it('spout'), ("Le bec verseur", 'Spout'),
      ("Il remplit ce qui passe dessous : seaux, bouteilles, et certaines fabrications.", "It fills what passes below: buckets, bottles, and some crafts.")),
    q('cr_flexible', 'cr_carter_cuivre cr_tuyau', 'p', it('hose_pulley'), ("La poulie à flexible", 'Hose Pulley'),
      ("Elle aspire un lac entier, de lave ou d'eau.", "It drains a whole lake of lava or water.")),
    q('cr_vapeur', 'cr_cuve cr_bruleur cr_toles_autres', 'f', it('steam_engine', 2), ("La machine à vapeur", 'Steam Engine'),
      ("Brûleurs sous la cuve, eau pompée dedans, moteurs sur les côtés : la plus forte source de rotation de Create.",
       "Burners under the tank, water pumped in, engines on the sides: Create's strongest rotation source.")),
    q('cr_sifflet', 'cr_vapeur', 'p', it('steam_whistle'), ("Le sifflet", 'Steam Whistle'),
      ("Posé sur la chaudière, il annonce la pause aux ouvriers.", "On the boiler, it calls the workers to break.")),
    q('cr_tuyau_malin', 'cr_tuyau cr_tube cr_tole_laiton', 'p', it('smart_fluid_pipe'), ("Le tuyau intelligent", 'Smart Pipe'),
      ("Un filtre à fluides dans la canalisation.", "A fluid filter inside your piping.")),
    q('cr_reservoir_dos', 'cr_toles_autres cr_arbre cr_plomberie', 'n', [it('copper_backtank'), it('copper_diving_helmet')], ("Le scaphandre", 'Diving Gear'),
      ("Réservoir d'air chargé par rotation et casque : respire sous l'eau longtemps.", "A backtank charged by rotation and a helmet: breathe underwater.")),
    q('cr_reservoir_netherite', 'cr_reservoir_dos', 'g', it('netherite_backtank'), ("Le scaphandre de netherite", 'Netherite Backtank'),
      ("Avec l'équipement complet de netherite, il permet de nager dans la lave.", "With a full netherite set you can swim in lava.")),
    q('cr_the', 'cr_bec', 'p', it('builders_tea'), ("Le thé des bâtisseurs", "Builder's Tea"),
      ("Du lait, des feuilles, une bouteille remplie au bec : de quoi travailler vite.", "Milk, leaves and a bottle filled at the spout: work faster.")),
    q('cr_gateau_base', 'cr_mixeur cr_broyeur cr_bruleur cr_plomberie', 'p', it('blaze_cake_base', 2), ("La base de gâteau", 'Blaze Cake Base'),
      ("Œuf, sucre et poussière de braise (du netherrack broyé), compactés au-dessus d'un brûleur allumé.", "Egg, sugar and cinder flour (crushed netherrack), compacted over a lit burner.")),
    q('cr_gateau', 'cr_gateau_base cr_bec cr_bruleur', 'n', it('blaze_cake', 2), ("Le gâteau de Blaze", 'Blaze Cake'),
      ("Rempli de lave au bec, il **surchauffe** le brûleur pour les recettes les plus exigeantes.", "Filled with lava, it **superheats** the burner for demanding recipes.")),
]

TRAINS = [
    q('cr_carter_rail', 'cr_carter_laiton cr_plaque_robuste', 'g', it('railway_casing', 4), ("Le carter ferroviaire", 'Railway Casing'),
      ("Plaque robuste appliquée sur un carter de laiton. La porte du réseau ferré.", "Sturdy sheet applied to a brass casing. The gateway to railways.")),
    q('cr_rails', 'cr_deployeur cr_convoyeur', 'n', it('track', 32), ("Les voies", 'Train Tracks'),
      ("Dalle, pépites de fer et presse. Les courbes se posent en visant le point d'arrivée.", "Slab, iron nuggets and press. Curves are placed by aiming at the end point.")),
    q('cr_gare', 'cr_carter_rail cr_rails', 'f', it('track_station'), ("La gare", 'Train Station'),
      ("Posée près d'une voie, elle assemble ta locomotive. Le réseau des Comptoirs n'avait pas mieux.", "Near a track, it assembles your locomotive.")),
    q('cr_commandes', 'cr_carter_rail cr_precision', 'n', it('controls'), ("Le poste de conduite", 'Train Controls'),
      ("Place-le dans la locomotive pour conduire toi-même.", "Put it in the locomotive to drive yourself.")),
    q('cr_horaire', 'cr_gare', 'g', it('schedule'), ("L'horaire", 'Train Schedule'),
      ("Donné au conducteur (un Blaze ou une créature assise), il rend le train autonome.", "Handed to a driver (a Blaze or seated mob), the train runs itself.")),
    q('cr_signaux', 'cr_gare cr_tube', 'n', [it('track_signal', 2), it('track_observer')], ("Signaux et détecteurs", 'Signals'),
      ("Les signaux découpent la ligne en cantons : plus de collisions.", "Signals split the line into blocks: no more crashes.")),
    q('cr_porte_train', 'cr_carter_rail', 'p', it('train_door', 2), ("La porte de train", 'Train Door'),
      ("Elle s'ouvre seule à quai.", "It opens by itself at the platform.")),
]

LOGISTIQUE = [
    q('cr_logistique', 'cr_alliage', 'p', ('check',), ('La logistique', 'Logistics'),
      ('Stocker, emballer, envoyer, afficher, monter : tout ce qui fait circuler les choses et les gens.',
       'Store, pack, send, display, lift: everything that moves goods and people.'), icon=c('white_postbox')),
    q('cr_coffre_fort', 'cr_toles cr_logistique', 'n', it('item_vault', 4), ("La réserve", 'Item Vault'),
      ("Un stockage extensible, fait pour les machines.", "Expandable storage made for machines.")),
    q('cr_emballeur', 'cr_coffre_fort cr_ventilateur', 'n', it('packager', 2), ("L'emballeur", 'Packager'),
      ("Il met le contenu d'un stockage en colis. Il faut d'abord du carton (pulpe pressée).", "It packs storage contents into packages. Make cardboard first.")),
    q('cr_lien_stock', 'cr_emballeur', 'g', it('stock_link', 2), ("Le lien de stock", 'Stock Link'),
      ("Il relie plusieurs réserves en un seul réseau commandable.", "It joins several vaults into one orderable network.")),
    q('cr_comptoir_stock', 'cr_lien_stock', 'g', it('stock_ticker'), ("Le magasinier", 'Stock Ticker'),
      ("Avec un Blaze ou un villageois assis à côté, tu commandes ton stock comme au Comptoir.", "With a seated keeper, order from your stock like at a counter.")),
    q('cr_demandeur', 'cr_lien_stock', 'n', it('redstone_requester'), ("La commande automatique", 'Redstone Requester'),
      ("Une commande fixe, lancée par la redstone.", "A fixed order, triggered by redstone.")),
    q('cr_jauge', 'cr_lien_stock cr_precision', 'f', it('factory_gauge'), ("La jauge d'usine", 'Factory Gauge'),
      ("Fixe un stock voulu : l'usine fabrique jusqu'à l'atteindre. L'automatisation totale.", "Set a target stock: the factory crafts until it is met.")),
    q('cr_chaine_colis', 'cr_carter cr_engrenage cr_logistique', 'p', it('chain_conveyor', 2), ("La chaîne aérienne", 'Chain Conveyor'),
      ("Elle transporte les colis, et toi aussi si tu t'y accroches avec une clé.", "It carries packages, and you, if you hang on with a wrench.")),
    q('cr_grenouille', 'cr_chaine_colis cr_coffre_fort', 'n', it('package_frogport', 2), ("La grenouille postière", 'Frogport'),
      ("Elle attrape les colis au vol selon leur adresse.", "It catches packages by their address.")),
    q('cr_boite_lettres', 'cr_alliage cr_logistique', 'p', it('white_postbox'), ("La boîte à colis", 'Postbox'),
      ("Une adresse pour envoyer des colis par train.", "An address to send packages by train.")),
    q('cr_etalage', 'cr_alliage cr_logistique', 'p', it('white_table_cloth', 2), ("La boutique", 'Table Cloth Shop'),
      ("Une nappe pour vendre ou exposer.", "A cloth to sell or display.")),
    q('cr_panneaux', 'cr_tube cr_logistique', 'p', [it('display_board', 4), it('nixie_tube', 4)], ("L'affichage", 'Displays'),
      ("Panneaux à palettes et tubes Nixie.", "Split-flap boards and Nixie tubes.")),
    q('cr_lien_affichage', 'cr_panneaux cr_carter_laiton', 'p', it('display_link'), ("La source d'affichage", 'Display Link'),
      ("Envoie heure, quantités ou niveaux vers un panneau.", "Send time, counts or levels to a board.")),
    q('cr_ascenseur', 'cr_carter_laiton cr_toles cr_logistique', 'g', it('elevator_pulley'), ("L'ascenseur", 'Elevator'),
      ("Un vrai ascenseur à étages, avec boutons d'appel.", "A real multi-floor lift with call buttons.")),
]

GRID_ROUAGES = '''
. . roue grande_roue
. arbre manivelle
alliage . engrenage cle lunettes mesures
. . . boite embrayage
. carter moulin . chaine
'''
GRID_ATELIER = '''
. meule farine
. convoyeur entonnoir
. . ventilateur
atelier presse toles toles_autres
. . . scie
. . . recolte
. . bassin mixeur
. foreuse
'''
GRID_LAITON = '''
quartz_rose tube
. . tole_laiton deployeur precision
.
bruleur laiton
zinc . carter_laiton crafteur broyeur obsidienne plaque_robuste
'''
GRID_INVENTIONS = '''
. vitesse
. sequence
. liaison
inventions main
. patates
. symetrie
. schema canon
'''
GRID_AUTOMATES = '''
. palier
. piston chassis
glu poulie
. portique
. wagonnet interface
. filtres
. goulotte_maline
entonnoir_laiton observateur
. bras
'''
GRID_FLUIDES = '''
. tuyau cuve vapeur sifflet
. . tuyau_malin
. . flexible
. . evier
plomberie carter_cuivre bec the
. gateau_base . gateau
. reservoir_dos reservoir_netherite
'''
GRID_TRAINS = '''
rails . signaux
. gare horaire
carter_rail
. commandes
. porte_train
'''
GRID_LOGISTIQUE = '''
. . . . comptoir_stock
. coffre_fort emballeur lien_stock demandeur
. . . . jauge
logistique chaine_colis grenouille
. boite_lettres
. etalage
. panneaux lien_affichage
. ascenseur
'''

CHAPTERS = [
    chapter('create_rouages', 1, c('cogwheel'), ('Create : les rouages', 'Create: Rotation'),
            ("Produire et transmettre la rotation.", "Make and carry rotation."), ROUAGES, GRID_ROUAGES, 'cr_'),
    chapter('create_atelier', 2, c('mechanical_press'), ('Create : l’atelier', 'Create: The Workshop'),
            ("Broyer, presser, mélanger, récolter.", "Grind, press, mix, harvest."), ATELIER, GRID_ATELIER, 'cr_'),
    chapter('create_laiton', 3, c('brass_ingot'), ('Create : le laiton', 'Create: Brass'),
            ("La chaleur, le laiton et l'assemblage de précision.", "Heat, brass and precision assembly."), LAITON, GRID_LAITON, 'cr_'),
    chapter('create_automates', 4, c('mechanical_arm'), ('Create : les automates', 'Create: Automatons'),
            ("Convois, tri et machines qui construisent.", "Contraptions, sorting and builders."), AUTOMATES, GRID_AUTOMATES, 'cr_'),
    chapter('create_inventions', 5, c('rotation_speed_controller'), ('Create : les inventions', 'Create: Inventions'),
            ("Régler, programmer, construire.", "Tune, program, build."), INVENTIONS, GRID_INVENTIONS, 'cr_'),
    chapter('create_fluides', 6, c('fluid_tank'), ('Create : fluides et vapeur', 'Create: Fluids and Steam'),
            ("Tuyaux, chaudières et scaphandres.", "Pipes, boilers and diving."), FLUIDES, GRID_FLUIDES, 'cr_'),
    chapter('create_trains', 7, c('track_station'), ('Create : les trains', 'Create: Trains'),
            ("Poser une ligne et la faire tourner seule.", "Lay a line and let it run."), TRAINS, GRID_TRAINS, 'cr_'),
    chapter('create_logistique', 8, c('packager'), ('Create : la logistique', 'Create: Logistics'),
            ("Colis, stocks et usines automatiques.", "Packages, stock and automated factories."), LOGISTIQUE, GRID_LOGISTIQUE, 'cr_'),
]
