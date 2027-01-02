from fiche import chapter, quest


def q(id, after, tier, goals, title, text, **kw):
    if isinstance(goals, str):
        goals = ('item', goals, 1)
    return quest(id, after, tier, goals, title, text, **kw)

M = 'minecraft:'
CR = 'pamhc2crops:'
FC = 'pamhc2foodcore:'
FE = 'pamhc2foodextended:'
TR = 'pamhc2trees:'
MA = 'mysticalagriculture:'
AG = 'mysticalagradditions:'
AM = 'alexsmobs:'
SB = 'skyzer_beyond:'


def crop(n):
    return CR + n + 'item'


def fc(n):
    return FC + n + 'item'


def fe(n):
    return FE + n + 'item'


def it(name, n=1):
    return ('item', name, n)


def give(name, n):
    return ('deliver', name, n)


def ev(name, n=1):
    return ('event', name, n)


def stat(name, n):
    return ('stat', M + name, n)


CHECK = ('check',)

SOURCES = [
    # jardins : générés dans le monde par les biome_modifier de pamhc2crops
    CR + 'shadedgarden', CR + 'windygarden', CR + 'soggygarden', CR + 'tropicalgarden', CR + 'aridgarden', CR + 'frostgarden',
    # récoltes : butin des jardins (loot_tables/blocks/*garden.json)
    crop('tomato'), crop('onion'), crop('lettuce'), crop('rice'), crop('soybean'), crop('corn'), crop('strawberry'),
    crop('garlic'), crop('peas'), crop('chilipepper'), crop('coffeebean'), crop('tealeaf'), crop('canola'), crop('peanut'),
    crop('cotton'), crop('grape'), crop('pineapple'), crop('cabbage'), crop('oats'), crop('spiceleaf'), crop('blueberry'),
    crop('agave'), crop('barley'), crop('bellpepper'), crop('cucumber'), crop('ginger'),
    # fruits et noix : butin des arbres de pamhc2trees
    TR + 'lemonitem', TR + 'cherryitem', TR + 'bananaitem', TR + 'cinnamonitem', TR + 'walnutitem', TR + 'peppercornitem',
    TR + 'maplesyrupitem', TR + 'coconutitem', TR + 'orangeitem', TR + 'vanillabeanitem',
    # Mystical : minerais, sculk de l'Overworld et du Nether ; graines à l'autel d'infusion (recettes à composants de
    # culture, illisibles par l'outil) ; essences par les cultures ; dépouilles de boss
    MA + 'prosperity_shard', MA + 'inferium_essence', MA + 'soulstone', MA + 'soulium_ore', MA + 'iron_seeds',
    MA + 'coal_seeds', MA + 'redstone_seeds', MA + 'gold_seeds', MA + 'diamond_seeds', MA + 'pig_seeds', MA + 'cow_seeds',
    MA + 'air_seeds', MA + 'earth_seeds', MA + 'water_seeds', MA + 'fire_seeds', MA + 'nature_seeds',
    MA + 'soulium_essence', MA + 'iron_essence',
    MA + 'air_essence', MA + 'earth_essence', MA + 'water_essence', MA + 'fire_essence', MA + 'fertilized_essence',
    MA + 'cognizant_dust', M + 'bee_nest', MA + 'soul_jar', AG + 'withering_soul', AG + 'dragon_scale', 
    # butin d'animaux (Alex's Mobs) et de la faune skyzéenne
    AM + 'raw_catfish', AM + 'lobster_tail', AM + 'kangaroo_meat', AM + 'emu_egg', AM + 'bison_fur',
    AM + 'banana_slug_slime', SB + 'seve_moss', SB + 'brass_chitin', SB + 'astral_dust', SB + 'sap_crystal',
    SB + 'rupture_residue',
    # Codex : butin des coffres
    SB + 'codex_fragment',
    # recettes Skyzer Beyond en forge:conditional, non lues par l'outil
    SB + 'sap_treat', SB + 'glider_harness', SB + 'awakening_core', SB + 'terminal_commande', SB + 'shipping_terminal',
    SB + 'auto_order_terminal', SB + 'auto_shipping_terminal',
    # avocat : butin d'arbre ; ingrédient du dictionnaire : butin ;
    # homard : ramassé au seau
    TR + 'avocadoitem', AM + 'animal_dictionary', AM + 'lobster_bucket',
]

# ---------------------------------------------------------------- le potager
POTAGER = [
    q('vie_pot_debut', '', 'p', CHECK, ('La terre nourricière', 'The Good Earth'),
      ("Les Skyzer bâtissaient des cités, mais ils mangeaient d'abord. Ici commence la vie : champs, cuisine, troupeaux et ruches.",
       "The Skyzer built cities, but they ate first. Here life begins: fields, kitchen, herds and hives."), icon=M + 'wheat'),
    q('vie_pot_houe', 'vie_pot_debut', 'p', M + 'iron_hoe', ('La houe', 'The Hoe'),
      ("Deux lingots de fer et deux bâtons. Clic droit sur la terre ou l'herbe pour la **labourer** ; une source d'eau à quatre blocs au plus la garde humide.",
       "Two iron ingots and two sticks. Right-click dirt or grass to **till** it; water within four blocks keeps it moist.")),
    q('vie_pot_seau', 'vie_pot_debut', 'p', M + 'water_bucket', ("L'eau du champ", 'Field Water'),
      ("Un seau (trois lingots de fer) puisé à la rivière. Une seule source irrigue un carré de neuf sur neuf, et l'eau servira aussi en cuisine.",
       "A bucket (three iron ingots) filled at a river. One source waters a nine by nine square, and water is used in cooking too.")),
    q('vie_pot_ble', 'vie_pot_houe', 'p', it(M + 'wheat', 32), ('Le blé', 'Wheat'),
      ("Les graines tombent des hautes herbes. Semé sur terre labourée et éclairée, le blé mûrit en quelques jours : la base du pain et des élevages.",
       "Seeds drop from tall grass. Sown on lit farmland, wheat ripens in a few days: the base of bread and husbandry.")),
    q('vie_pot_pain', 'vie_pot_ble', 'p', it(M + 'bread', 16), ('Le pain', 'Bread'),
      ("Trois blés alignés à l'établi. Plusieurs plats demandent un « pain » : hamburgers, croque-monsieur, sandwichs.",
       "Three wheat in a row. Many dishes need bread: burgers, grilled cheese, sandwiches.")),
    q('vie_pot_composteur', 'vie_pot_ble', 'p', M + 'composter', ('Le composteur', 'Composter'),
      ("Sept dalles de bois. Les surplus de graines et de récoltes y deviennent de la **poudre d'os**, qui fait pousser d'un coup.",
       "Seven wooden slabs. Spare seeds and crops become **bone meal**, which makes plants grow at once.")),
    q('vie_pot_os', 'vie_pot_composteur', 'p', it(M + 'bone_meal', 32), ("La poudre d'os", 'Bone Meal'),
      ("Du composteur ou des os de squelette. Gardez-en : elle entre plus tard dans l'arrosoir et l'engrais mystique.",
       "From the composter or skeleton bones. Keep some: later it goes into the watering can and mystical fertilizer.")),
    q('vie_pot_legumes', 'vie_pot_seau', 'p', [it(M + 'carrot', 16), it(M + 'potato', 16)], ('Carottes et patates', 'Carrots, Potatoes'),
      ("Trouvées dans les champs des villages ou parfois sur les zombies. Elles se replantent telles quelles et nourrissent cochons et lapins.",
       "Found in village fields or on zombies. Replant them as they are; they feed pigs and rabbits.")),
    q('vie_pot_betterave', 'vie_pot_legumes', 'p', it(M + 'beetroot', 16), ('La betterave', 'Beetroot'),
      ("Graines dans les coffres et les villages. En cuisine, elle donne des betteraves au vinaigre et des burgers végétaux.",
       "Seeds from chests and villages. In the kitchen it makes pickled beets and beet burgers.")),
    q('vie_pot_courges', 'vie_pot_seau', 'p', [it(M + 'pumpkin', 8), it(M + 'melon_slice', 16)], ('Citrouilles, melons', 'Pumpkins, Melons'),
      ("Les graines poussent en tige et posent le fruit sur le bloc voisin : laissez une case libre à côté. Soupes, tartes et jus vous attendent.",
       "The stem drops its fruit on a neighbouring block: leave one free. Soups, pies and juices await.")),
    q('vie_pot_canne', 'vie_pot_seau', 'p', [it(M + 'sugar_cane', 32), it(M + 'sugar', 16)], ('La canne à sucre', 'Sugar Cane'),
      ("Au bord de l'eau, sur sable ou terre. Le sucre entre dans presque tous les desserts ; le papier, dans les livres.",
       "On sand or dirt next to water. Sugar goes into nearly every dessert; paper into books.")),
    q('vie_pot_cacao', 'vie_pot_canne', 'p', it(M + 'cocoa_beans', 16), ('Le cacao', 'Cocoa'),
      ("Les fèves de cacao s'accrochent aux troncs de bois de jungle. Elles donneront chocolat et poudre de cacao.",
       "Cocoa beans grow on jungle logs. They become chocolate and cocoa powder.")),
    q('vie_pot_semeur', 'vie_pot_pain vie_pot_os', 'p', stat('animals_bred', 10), ('Le fermier accompli', 'Seasoned Farmer'),
      ("Du blé aux vaches et aux moutons, des carottes aux cochons, des graines aux poules : **dix naissances**. Le champ nourrit désormais le troupeau.",
       "Wheat for cows and sheep, carrots for pigs, seeds for hens: **ten births**. The field now feeds the herd."), icon=M + 'hay_block'),
]
GRID_POTAGER = '''
. houe ble pain . semeur
. . . composteur os
debut . . . .
. seau legumes betterave .
. . courges . .
. . canne cacao .
'''

# ---------------------------------------------------------------- les jardins
JARDINS = [
    q('vie_jar_debut', '', 'p', CHECK, ('Les jardins sauvages', 'Wild Gardens'),
      ("Des touffes appelées **jardins** poussent dans le monde. Cassez-en une : elle donne une des plantes de son climat. Six climats, six jardins.",
       "Clumps called **gardens** grow in the world. Break one: it gives a plant of its climate. Six climates, six gardens."), icon=CR + 'shadedgarden'),
    q('vie_jar_ombre', 'vie_jar_debut', 'p', [it(crop('tomato'), 4), it(crop('garlic'), 4)], ('Jardin ombragé', 'Shaded Garden'),
      ("Dans les **forêts**. Tomate, ail, haricot, radis, poireau, patate douce, feuilles de thé et d'épices. La tomate ouvre sauces et pizzas.",
       "In **forests**. Tomato, garlic, bean, radish, leek, sweet potato, tea and spice leaves. Tomato opens sauces and pizzas.")),
    q('vie_jar_the', 'vie_jar_ombre', 'p', [it(crop('tealeaf'), 8), it(crop('spiceleaf'), 8)], ('Thé et aromates', 'Tea and Herbs'),
      ("La feuille de thé se chauffe au **feu de camp** pour un thé chaud ; la feuille d'épices relève soupes, sauces et saucisses. Replantez-les.",
       "Tea leaf cooks on a **campfire** into hot tea; spice leaf seasons soups, sauces and sausages. Replant them.")),
    q('vie_jar_vent', 'vie_jar_debut', 'p', [it(crop('corn'), 8), it(crop('onion'), 8)], ('Jardin venteux', 'Windy Garden'),
      ("Dans les **plaines** et les **savanes**. Maïs, oignon, laitue, fraise, poivron, cacahuète, colza, orge. Le maïs mène aux tortillas.",
       "In **plains** and **savannas**. Corn, onion, lettuce, strawberry, bell pepper, peanut, canola, barley. Corn leads to tortillas.")),
    q('vie_jar_colza', 'vie_jar_vent', 'n', it(crop('canola'), 16), ('Le colza', 'Canola'),
      ("Deux colzas passés au **rouleau** donnent quatre doses d'**huile de cuisson** : indispensable aux frites et aux fritures.",
       "Two canola under the **roller** give four **cooking oil**: needed for fries and fried food.")),
    q('vie_jar_salade', 'vie_jar_vent', 'p', [it(crop('lettuce'), 8), it(crop('strawberry'), 8)], ('Laitues et fraises', 'Lettuce, Strawberries'),
      ("La laitue garnit burgers et tacos, la fraise donne jus, confiture et tarte. Une récolte en graines à l'établi relance le champ.",
       "Lettuce fills burgers and tacos; strawberries make juice, jam and pie. Turn one crop into seeds to replant.")),
    q('vie_jar_marais', 'vie_jar_debut', 'p', it(crop('rice'), 16), ('Jardin détrempé', 'Soggy Garden'),
      ("Dans les **marais** et lieux humides. Riz, asperge, myrtille, canneberge, raisin vert, chou frisé, gombo. Le riz est la base des sushis.",
       "In **swamps** and wet places. Rice, asparagus, blueberry, cranberry, green grape, kale, okra. Rice is the base of sushi.")),
    q('vie_jar_tropique', 'vie_jar_debut', 'p', [it(crop('soybean'), 8), it(crop('coffeebean'), 8)], ('Jardin tropical', 'Tropical Garden'),
      ("En **jungle** et près des océans chauds. Soja, café, ananas, raisin, gingembre, kiwi, sésame. Le soja donne tofu et sauce soja.",
       "In **jungles** and by warm oceans. Soybean, coffee, pineapple, grape, ginger, kiwi, sesame. Soy makes tofu and soy sauce.")),
    q('vie_jar_cafe', 'vie_jar_tropique', 'p', it(crop('hotcoffee'), 4), ('Le café chaud', 'Hot Coffee'),
      ("Un grain de café sur le **feu de camp** : un café. Trois cafés et du sucre à la casserole font un expresso.",
       "A coffee bean on a **campfire** gives coffee. Three coffees and sugar in a pot make an espresso.")),
    q('vie_jar_aride', 'vie_jar_debut', 'p', it(crop('agave'), 4), ('Jardin aride', 'Arid Garden'),
      ("Dans les biomes **secs**. Agave, manioc, pois chiche, lentille, cactus, nopal, baie de lyciet. De quoi nourrir une expédition au désert.",
       "In **dry** biomes. Agave, cassava, chickpea, lentil, cactus fruit, nopales, wolfberry. Food for a desert trek.")),
    q('vie_jar_froid', 'vie_jar_debut', 'p', [it(crop('cabbage'), 4), it(crop('peas'), 8)], ('Jardin givré', 'Frosty Garden'),
      ("Dans les forêts de **conifères**. Chou, petits pois, avoine, coton, brocoli, épinard, framboise. Les pois garnissent riz frit et tourtes.",
       "In **coniferous** forests. Cabbage, peas, oats, cotton, broccoli, spinach, raspberry. Peas fill fried rice and pies.")),
    q('vie_jar_coton', 'vie_jar_froid', 'p', it(crop('cotton'), 16), ('Le coton', 'Cotton'),
      ("Le coton se cultive comme le reste, à partir de sa graine. Une fibre de plus à côté de la laine de vos moutons.",
       "Cotton is grown like the rest from its seed. One more fibre beside your sheep's wool.")),
    q('vie_jar_collection', 'vie_jar_colza vie_jar_salade vie_jar_the', 'g',
      [it(crop('rice'), 32), it(crop('soybean'), 32), it(crop('corn'), 32), it(crop('tomato'), 32)], ('Le grenier', 'The Granary'),
      ("Trente-deux riz, sojas, maïs et tomates. Quatre climats réunis dans vos champs : la cuisine peut tourner sans repartir en cueillette.",
       "Thirty-two rice, soybeans, corn and tomatoes. Four climates in your fields: the kitchen runs without foraging.")),
]
GRID_JARDINS = '''
. ombre the . .
. vent colza collection .
debut . salade . .
. marais . . .
. tropique cafe . .
. aride . . .
. froid coton . .
'''

# ---------------------------------------------------------------- les vergers
VERGERS = [
    q('vie_ver_debut', '', 'p', CHECK, ('Les vergers', 'Orchards'),
      ("Les arbres fruitiers sauvages poussent selon les biomes : forêts, terres humides, jungles. Repérez les fruits dans le feuillage et cueillez-les.",
       "Wild fruit trees grow by biome: forests, wetlands, jungles. Spot the fruit in the leaves and pick it."), icon=M + 'apple'),
    q('vie_ver_pomme', 'vie_ver_debut', 'p', it(M + 'apple', 16), ('La pomme', 'Apples'),
      ("Des pommiers de forêt ou des feuilles de chêne. Huit pommes et une pousse quelconque donnent un plant de pommier.",
       "From forest apple trees or oak leaves. Eight apples and any sapling give an apple sapling.")),
    q('vie_ver_plant', 'vie_ver_pomme', 'p', it(TR + 'apple_sapling', 4), ('Le plant de pommier', 'Apple Sapling'),
      ("Plantez-le comme un arbre ordinaire : ses fruits repoussent dans le feuillage. La même recette, huit fruits et une pousse, vaut pour les autres arbres.",
       "Plant it like any tree: fruit regrows in its leaves. The same recipe, eight fruit and a sapling, works for other trees.")),
    q('vie_ver_cisailles', 'vie_ver_plant', 'p', M + 'shears', ('Les cisailles', 'Shears'),
      ("Deux lingots de fer. Sur un bloc-fruit, elles ramassent le **fruit entier** au lieu du seul fruit mûr. Elles tondent aussi vos moutons.",
       "Two iron ingots. On a fruit block they take the **whole block** instead of the ripe fruit. They also shear sheep.")),
    q('vie_ver_agrumes', 'vie_ver_debut', 'p', [it(TR + 'lemonitem', 8), it(TR + 'orangeitem', 8)], ('Citrons et oranges', 'Lemons, Oranges'),
      ("Deux citrons et du sucre au bol font la limonade. Les agrumes donnent aussi jus, confitures et tartes.",
       "Two lemons and sugar in a bowl make lemonade. Citrus also gives juices, jams and pies.")),
    q('vie_ver_cerise', 'vie_ver_agrumes', 'p', it(TR + 'cherryitem', 8), ('La cerise', 'Cherries'),
      ("La cerise couronne le gâteau de fête et la glace. Un plant planté près de la maison évite de repartir la chercher.",
       "Cherries top the holiday cake and ice cream. A sapling by your home saves the trip.")),
    q('vie_ver_tropiques', 'vie_ver_debut', 'p', [it(TR + 'bananaitem', 8), it(TR + 'coconutitem', 4)], ('Banane et coco', 'Banana, Coconut'),
      ("Sous les tropiques. La coco parfume les currys, la banane finit en banana split.",
       "In the tropics. Coconut flavours curries, bananas end up in a banana split.")),
    q('vie_ver_epices', 'vie_ver_tropiques', 'p', [it(TR + 'cinnamonitem', 8), it(TR + 'peppercornitem', 8)], ('Cannelle et poivre', 'Cinnamon, Pepper'),
      ("Deux arbres à épices. Au **moulin de cuisine** : cannelle moulue et poivre noir, la base des mélanges d'épices.",
       "Two spice trees. Through the **grinder**: ground cinnamon and black pepper, the base of spice mixes.")),
    q('vie_ver_erable', 'vie_ver_debut', 'p', [it(TR + 'maplesyrupitem', 8), it(TR + 'walnutitem', 8)], ('Érable et noix', 'Maple and Walnut'),
      ("Le sirop d'érable couronne les crêpes ; la noix entre dans le baklava. Les noix se grillent aussi.",
       "Maple syrup tops pancakes; walnuts go into baklava. Nuts can also be roasted.")),
    q('vie_ver_vanille', 'vie_ver_epices vie_ver_erable', 'p', it(TR + 'vanillabeanitem', 8), ('La gousse de vanille', 'Vanilla Bean'),
      ("Au four de cuisine, la gousse devient de la vanille pour la glace. Les Comptoirs en faisaient venir par caisses entières.",
       "In the bakeware the bean becomes vanilla for ice cream. The Counters shipped it by the crate.")),
]
GRID_VERGERS = '''
. pomme plant cisailles
. agrumes cerise .
debut . . .
. tropiques epices vanille
. erable . .
'''

# ---------------------------------------------------------------- la cuisine
CUISINE = [
    q('vie_cui_planche', '', 'n', it(fc('cuttingboard')), ('La planche à découper', 'Cutting Board'),
      ("Un lingot de cuivre, un bâton, une planche. Les ustensiles de cuisine **restent dans la grille** et servent sans fin. La planche assemble salades et sandwichs.",
       "A copper ingot, a stick, a plank. Kitchen tools **stay in the grid** and last forever. The board assembles salads and sandwiches.")),
    q('vie_cui_marmite', 'vie_cui_planche', 'p', [it(fc('pot')), it(fc('skillet'))], ('Marmite et poêle', 'Pot and Skillet'),
      ("Cuivre et bâton, dans deux formes différentes. La marmite fait sel, beurre, fromage et soupes ; la poêle, œufs, toasts et burgers.",
       "Copper and a stick in two shapes. The pot makes salt, butter, cheese and soups; the skillet, eggs, toast and burgers.")),
    q('vie_cui_casserole', 'vie_cui_marmite', 'p', [it(fc('saucepan')), it(fc('mixingbowl'))], ('Casserole et saladier', 'Saucepan and Bowl'),
      ("La casserole cuit yaourt, chocolat, caramel et confitures ; le saladier mélange pâte, crème et glace.",
       "The saucepan makes yogurt, chocolate, caramel and jam; the mixing bowl mixes dough, cream and ice cream.")),
    q('vie_cui_four', 'vie_cui_planche', 'p', [it(fc('bakeware')), it(fc('juicer'))], ('Moule et presse', 'Bakeware and Juicer'),
      ("Deux ustensiles en **terre cuite** : le moule pour tartes, gâteaux et plats au four ; la presse pour jus, mayonnaise et sauces.",
       "Two **terracotta** tools: bakeware for pies, cakes and oven dishes; the juicer for juices, mayonnaise and sauces.")),
    q('vie_cui_moulin', 'vie_cui_planche', 'p', [it(fc('grinder')), it(fc('roller'))], ('Moulin et rouleau', 'Grinder and Roller'),
      ("Le moulin (andésite) broie farine, viande et épices ; le rouleau (bâton et bûche) presse l'huile et étire les pâtes.",
       "The grinder (andesite) grinds flour, meat and spices; the roller (stick and log) presses oil and rolls pasta.")),
    q('vie_cui_sel', 'vie_cui_marmite', 'p', [it(fc('freshwater'), 8), it(fc('salt'), 8)], ('Eau et sel', 'Water and Salt'),
      ("Un seau d'eau donne huit **eaux fraîches** ; une eau à la marmite donne du sel. Les deux reviennent dans des dizaines de recettes.",
       "A water bucket gives eight **fresh water**; water in the pot gives salt. Both come back in dozens of recipes.")),
    q('vie_cui_lait', 'vie_cui_sel', 'p', it(fc('freshmilk'), 16), ('Le lait', 'Milk'),
      ("Trayez une vache avec un seau : huit doses de **lait frais** par seau.", "Milk a cow with a bucket: eight **fresh milk** per bucket.")),
    q('vie_cui_beurre', 'vie_cui_lait vie_cui_casserole', 'p', [it(fc('butter'), 8), it(fc('cheese'), 8), it(fc('cream'), 4)], ('La crémerie', 'The Dairy'),
      ("**Beurre** à la marmite, **fromage** à la marmite avec du sel, **crème** au saladier. Les grands plats en réclament sans cesse.",
       "**Butter** in the pot, **cheese** in the pot with salt, **cream** in the bowl. Great dishes keep asking for them.")),
    q('vie_cui_yaourt', 'vie_cui_beurre', 'p', it(fc('yogurt'), 8), ('Le yaourt', 'Yogurt'),
      ("Du lait à la casserole. Avec un fruit, il se parfume ; avec des épices, il part dans le curry.",
       "Milk in the saucepan. Add fruit to flavour it, or spices for curry.")),
    q('vie_cui_farine', 'vie_cui_moulin', 'p', [it(fc('flour'), 16), it(fc('dough'), 16)], ('Farine et pâte', 'Flour and Dough'),
      ("Blé (ou patate, graines de tournesol) au moulin : farine. Farine, eau et sel au saladier : **deux pâtes**. La pâte fait tartes, croissants, pizzas et tourtes.",
       "Wheat (or potato, sunflower seeds) in the grinder: flour. Flour, water and salt in the bowl: **two dough**. Dough makes pies, croissants and pizza.")),
    q('vie_cui_pates', 'vie_cui_farine', 'p', [it(fc('pasta'), 8), it(fc('batter'), 8)], ('Pâtes et pâte à frire', 'Pasta and Batter'),
      ("La pâte passée au rouleau donne des **pâtes** ; farine, lait et œuf au saladier font la **pâte à frire** des gâteaux et des crêpes.",
       "Dough under the roller gives **pasta**; flour, milk and egg make the **batter** for cakes and pancakes.")),
    q('vie_cui_huile', 'vie_cui_moulin', 'p', it(fc('cookingoil'), 8), ("L'huile", 'Cooking Oil'),
      ("Deux colzas (jardin venteux) sous le rouleau : quatre huiles. Frites, poulet frit, crêpes et gaufres en dépendent.",
       "Two canola (windy garden) under the roller: four oils. Fries, fried chicken, pancakes and waffles need it.")),
    q('vie_cui_condiments', 'vie_cui_four', 'p', [it(fc('mayonaise'), 4), it(fe('ketchup'), 4)], ('Mayo et ketchup', 'Mayo and Ketchup'),
      ("À la presse : un œuf pour la mayonnaise, une tomate pour le ketchup. Les burgers demandent un condiment.",
       "In the juicer: an egg makes mayonnaise, a tomato makes ketchup. Burgers need a condiment.")),
    q('vie_cui_bouillon', 'vie_cui_marmite vie_cui_sel', 'p', it(fc('stock'), 8), ('Le bouillon', 'Stock'),
      ("Des os, de la viande ou du poisson crus à la marmite : le bouillon, cœur des soupes et des nouilles.",
       "Bones, raw meat or fish in the pot: stock, the heart of soups and noodle bowls.")),
    q('vie_cui_chocolat', 'vie_cui_casserole', 'p', [it(fc('chocolatebar'), 8), it(fc('cocoapowder'), 8)], ('Le chocolat', 'Chocolate'),
      ("Fèves de cacao : à la casserole pour la tablette, au moulin pour la poudre. Gâteaux, lait chocolaté et fondants suivent.",
       "Cocoa beans: saucepan for bars, grinder for powder. Cakes, chocolate milk and fudge follow.")),
]
GRID_CUISINE = '''
. marmite sel lait beurre yaourt
. . . . bouillon .
. . casserole chocolat . .
planche . . . . .
. four condiments . . .
. moulin farine pates . .
. . huile . . .
'''

# ---------------------------------------------------------------- les grands plats
PLATS = [
    q('vie_pla_debut', '', 'p', CHECK, ('La table des Skyzer', 'The Skyzer Table'),
      ("Vos ustensiles sont prêts (chapitre **La cuisine**). Des plats plus riches nourrissent mieux et rassasient plus longtemps.",
       "Your tools are ready (see **The Kitchen**). Richer dishes feed better and keep you full longer."), icon=fc('stew')),
    q('vie_pla_oeuf', 'vie_pla_debut', 'p', [it(fc('friedegg'), 4), it(fc('toast'), 8)], ('Petit déjeuner', 'Breakfast'),
      ("Poêle : un œuf ; pain et beurre pour deux **toasts**. Le toast sert ensuite de base aux confitures et au pain à l'ail.",
       "Skillet: an egg; bread and butter for two **toasts**. Toast then carries jam and garlic bread.")),
    q('vie_pla_confiture', 'vie_pla_oeuf', 'p', [it(fc('applejuice'), 4), it(fc('applejelly'), 4)], ('Confiture de pommes', 'Apple Jelly'),
      ("Deux pommes à la presse : un jus. Jus et sucre à la casserole : une confiture. Le schéma vaut pour presque tous les fruits.",
       "Two apples in the juicer: juice. Juice and sugar in the saucepan: jelly. The pattern works for most fruit.")),
    q('vie_pla_dejeuner', 'vie_pla_confiture', 'n', it(fc('applejellytoast'), 8), ('La tartine', 'Jelly Toast'),
      ("Toast et confiture sur la planche. Simple, nourrissant, et déjà bien meilleur que du pain sec.",
       "Toast and jelly on the board. Simple, filling, and far better than dry bread.")),
    q('vie_pla_soupes', 'vie_pla_debut', 'p', [it(fc('potatosoup'), 4), it(fc('pumpkinsoup'), 4)], ('Les soupes', 'Soups'),
      ("Un légume et un **bouillon** à la marmite. Patate et citrouille d'abord ; tomate, brocoli et oignon ensuite.",
       "A vegetable and **stock** in the pot. Potato and pumpkin first; tomato, broccoli and onion later.")),
    q('vie_pla_ragout', 'vie_pla_soupes', 'p', it(fc('stew'), 4), ('Le ragoût', 'Stew'),
      ("Viande crue, deux légumes et de la farine à la marmite. Le repas du mineur qui part pour la journée.",
       "Raw meat, two vegetables and flour in the pot. The meal of a miner out for the day.")),
    q('vie_pla_burger', 'vie_pla_debut', 'p', it(fc('basichamburger'), 4), ('Le hamburger', 'Hamburger'),
      ("Bœuf haché (moulin), condiment et pain, à la poêle. Le début d'une longue carte de burgers.",
       "Ground beef (grinder), a condiment and bread in the skillet. The start of a long burger menu.")),
    q('vie_pla_deluxe', 'vie_pla_burger', 'n', it(fe('deluxecheeseburger'), 4), ('Le burger complet', 'Deluxe Cheeseburger'),
      ("Bœuf haché, fromage, laitue, oignon, condiment et pain. Il faut un élevage, une crémerie et un potager pour le servir.",
       "Ground beef, cheese, lettuce, onion, condiment and bread. It takes a herd, a dairy and a garden.")),
    q('vie_pla_frites', 'vie_pla_debut', 'p', it(fc('fries'), 8), ('Les frites', 'Fries'),
      ("Patate, huile et sel à la marmite. Elles accompagnent le poisson pané et les menus complets.",
       "Potato, oil and salt in the pot. They go with battered fish and full meals.")),
    q('vie_pla_poulet', 'vie_pla_frites', 'p', [it(fc('friedchicken'), 4), it(fc('mashedpotatoes'), 4)], ('Poulet et purée', 'Chicken and Mash'),
      ("Poulet cru, farine et huile à la marmite ; la purée veut une patate cuite, du beurre et du sel au saladier.",
       "Raw chicken, flour and oil in the pot; mash needs a baked potato, butter and salt in the bowl.")),
    q('vie_pla_diner', 'vie_pla_poulet', 'n', it(fc('chickendinner'), 4), ('Le dîner dominical', 'Chicken Dinner'),
      ("Poulet frit, purée et un légume sur la planche. Votre première grande assiette composée.",
       "Fried chicken, mash and a vegetable on the board. Your first great composed plate.")),
    q('vie_pla_tarte', 'vie_pla_debut', 'p', it(fc('applepie'), 4), ('La tarte aux pommes', 'Apple Pie'),
      ("Sucre, pomme et pâte dans le moule. Fraise, citron ou miel remplacent la pomme pour d'autres tartes.",
       "Sugar, apple and dough in the bakeware. Strawberry, lemon or honey make other pies.")),
    q('vie_pla_gateaux', 'vie_pla_tarte', 'p', [it(fc('chocolatecake'), 2), it(fc('cheesecake'), 2)], ('Les gâteaux', 'Cakes'),
      ("Sucre, pâte à frire, et chocolat ou fromage, dans le moule.", "Sugar, batter, and chocolate or cheese, in the bakeware.")),
    q('vie_pla_festin', 'vie_pla_deluxe vie_pla_diner vie_pla_gateaux', 'f',
      [it(fe('lasagna'), 8), it(fe('cottagepie'), 8), it(fe('supremepizza'), 8)], ('Le grand festin', 'The Grand Feast'),
      ("**Lasagnes**, **tourte** au bœuf et **pizza suprême**, huit de chaque. Pâtes, fromage, tomate, ail, poivron, pepperoni : toute la maison y travaille. Un festin digne d'un Comptoir.",
       "**Lasagna**, **cottage pie** and **supreme pizza**, eight each. Pasta, cheese, tomato, garlic, pepper, pepperoni: the whole household helps. A feast fit for a Counter.")),
]
GRID_PLATS = '''
. oeuf confiture dejeuner .
. soupes ragout . .
. burger . deluxe .
debut . . . festin
. frites poulet diner .
. tarte . gateaux .
'''

# ---------------------------------------------------------------- l'élevage
ELEVAGE = [
    q('vie_ele_enclos', '', 'p', [it(M + 'oak_fence', 24), it(M + 'oak_fence_gate', 2)], ("L'enclos", 'The Pen'),
      ("Des clôtures et un portillon. Attirez les bêtes avec leur nourriture en main, refermez, puis nourrissez-en deux pour un petit.",
       "Fences and a gate. Lure animals with their food, close up, then feed two for a baby.")),
    q('vie_ele_vache', 'vie_ele_enclos', 'p', [it(M + 'milk_bucket'), it(M + 'leather', 8)], ('Les vaches', 'Cows'),
      ("Blé pour les reproduire. Lait pour la crémerie, cuir pour les livres et le sac.",
       "Wheat breeds them. Milk for the dairy, leather for books and bags.")),
    q('vie_ele_mouton', 'vie_ele_enclos', 'p', it(M + 'white_wool', 16), ('Les moutons', 'Sheep'),
      ("Tondus aux cisailles, ils donnent jusqu'à trois laines et broutent pour repousser. Les autels mystiques en demandent de la colorée.",
       "Shorn, they give up to three wool and graze to regrow. Mystical altars want coloured wool.")),
    q('vie_ele_poule', 'vie_ele_enclos', 'p', [it(M + 'egg', 16), it(M + 'feather', 16)], ('Les poules', 'Chickens'),
      ("Des graines pour les reproduire. Les œufs vont en cuisine, les plumes aux flèches.",
       "Seeds breed them. Eggs for the kitchen, feathers for arrows.")),
    q('vie_ele_porc', 'vie_ele_enclos', 'p', it(M + 'porkchop', 16), ('Les cochons', 'Pigs'),
      ("Carotte, patate ou betterave. Le porc haché au moulin garnit hot-dogs et burgers.",
       "Carrot, potato or beetroot. Ground pork fills hot dogs and burgers.")),
    q('vie_ele_cheval', 'vie_ele_mouton vie_ele_vache', 'n', [it(M + 'lead', 2), it(M + 'hay_block', 4)], ('Laisses et foin', 'Leads and Hay'),
      ("La laisse (fil et boule de slime) ramène les bêtes ; la botte de foin (neuf blés) soigne les chevaux apprivoisés.",
       "Leads (string and slimeball) bring animals home; hay bales heal tamed horses.")),
    q('vie_ele_dico', 'vie_ele_cheval', 'n', it(AM + 'animal_dictionary'), ('Le dictionnaire', 'Animal Dictionary'),
      ("Un livre, une teinture verte et une trouvaille animale. Il décrit la faune d'**Alex's Mobs** : où la trouver, ce qu'elle mange, ce qu'elle donne.",
       "A book, green dye and an animal find. It describes **Alex's Mobs** fauna: where to find it, what it eats, what it gives.")),
    q('vie_ele_emeu', 'vie_ele_dico', 'p', it(AM + 'boiled_emu_egg', 4), ("L'œuf d'émeu", 'Emu Egg'),
      ("Les émeus vivent en **savane** et dans les badlands. Leur œuf se cuit au four ou au feu de camp. Ne les attaquez pas sans armure.",
       "Emus live in **savannas** and badlands. Boil their egg in a furnace or campfire. Do not attack them unarmoured.")),
    q('vie_ele_kangourou', 'vie_ele_dico', 'p', it(AM + 'kangaroo_burger', 4), ('Burger de kangourou', 'Kangaroo Burger'),
      ("La viande de kangourou, cuite, entre deux pains. Les kangourous de savane se défendent à coups de pattes.",
       "Cooked kangaroo meat between two breads. Savanna kangaroos kick back hard.")),
    q('vie_ele_bison', 'vie_ele_dico', 'p', it(AM + 'bison_fur', 4), ('La fourrure de bison', 'Bison Fur'),
      ("Les bisons des plaines se tondent aux cisailles. Approchez doucement : ils chargent.",
       "Plains bison can be sheared. Approach gently: they charge.")),
    q('vie_ele_colibri', 'vie_ele_dico', 'p', it(AM + 'hummingbird_feeder'), ('La mangeoire', 'Bird Feeder'),
      ("Cuivre, tournesols et bouteille. Remplie d'eau et de sucre, elle retient les **colibris**, qui pollinisent les cultures mieux que les abeilles.",
       "Copper, sunflowers and a bottle. Filled with water and sugar it keeps **hummingbirds**, better pollinators than bees.")),
    q('vie_ele_troupeau', 'vie_ele_porc vie_ele_poule', 'g', stat('animals_bred', 100), ('Cent naissances', 'A Hundred Births'),
      ("Cent petits nés de vos soins. Votre ferme nourrit désormais une cité entière.",
       "A hundred young born under your care. Your farm could feed a city."), icon=M + 'golden_carrot'),
]
GRID_ELEVAGE = '''
. vache . . .
. mouton cheval dico emeu
enclos . . . kangourou
. poule . troupeau bison
. porc . . colibri
'''

# ---------------------------------------------------------------- la pêche
PECHE = [
    q('vie_pec_canne', '', 'n', M + 'fishing_rod', ('La canne à pêche', 'Fishing Rod'),
      ("Trois bâtons et deux fils. Lancez dans l'eau et relevez quand le flotteur plonge. Sous la pluie, ça mord plus vite.",
       "Three sticks and two string. Cast and reel when the bobber dips. Fish bite faster in rain.")),
    q('vie_pec_prise', 'vie_pec_canne', 'p', stat('fish_caught', 10), ('Premières prises', 'First Catches'),
      ("Pêchez dix poissons. La canne remonte aussi parfois des trésors : arcs, livres, selles.",
       "Catch ten fish. The rod sometimes pulls treasure too: bows, books, saddles."), icon=M + 'cod'),
    q('vie_pec_cuit', 'vie_pec_prise', 'p', [it(M + 'cooked_cod', 8), it(M + 'cooked_salmon', 8)], ('Poisson grillé', 'Grilled Fish'),
      ("Au four ou au fumoir. Cru, le poisson sert aussi aux sushis et aux tacos.",
       "In a furnace or smoker. Raw fish also goes into sushi and tacos.")),
    q('vie_pec_batons', 'vie_pec_prise', 'n', [it(fc('groundfish'), 4), it(fc('fishsticks'), 4)], ('Bâtonnets de poisson', 'Fish Sticks'),
      ("Poisson au moulin, puis au moule avec de la farine. Demande les ustensiles du chapitre **La cuisine**.",
       "Fish through the grinder, then into the bakeware with flour. Needs the **Kitchen** tools.")),
    q('vie_pec_fishchips', 'vie_pec_batons', 'p', it(fc('fishandchips'), 4), ('Poisson-frites', 'Fish and Chips'),
      ("Poisson cru, farine et frites à la marmite.", "Raw fish, flour and fries in the pot.")),
    q('vie_pec_sushi', 'vie_pec_cuit', 'n', [it(fe('sushi'), 4), it(fe('californiaroll'), 4)], ('Sushis et makis', 'Sushi and Rolls'),
      ("Poisson cru, **algues** et riz sur la planche ; le rouleau californien ajoute avocat et concombre.",
       "Raw fish, **kelp** and rice on the board; the California roll adds avocado and cucumber.")),
    q('vie_pec_homard', 'vie_pec_canne', 'p', it(AM + 'cooked_lobster_tail', 4), ('La queue de homard', 'Lobster Tail'),
      ("Les homards marchent sous l'eau près des **plages**. Abattus, ils laissent parfois leur queue, à cuire.",
       "Lobsters crawl underwater near **beaches**. Slain, they sometimes drop a tail to cook.")),
    q('vie_pec_chat', 'vie_pec_canne', 'p', it(AM + 'cooked_catfish', 4), ('Le poisson-chat', 'Catfish'),
      ("Dans les rivières et les marais. Les grands spécimens des marais gobent de petites créatures : gare à vos animaux.",
       "In rivers and swamps. Big swamp catfish swallow small creatures: watch your pets.")),
    q('vie_pec_seau', 'vie_pec_homard', 'p', it(AM + 'lobster_bucket'), ('Un vivier', 'A Fish Pond'),
      ("Un homard se ramasse dans un seau d'eau. Relâchez-en chez vous : un vivier à portée de cuisine.",
       "Scoop a lobster into a water bucket. Release some at home: a pond beside the kitchen.")),
    q('vie_pec_maitre', 'vie_pec_fishchips vie_pec_sushi', 'n', stat('fish_caught', 100), ('Maître pêcheur', 'Master Angler'),
      ("Cent poissons. Les Comptoirs vous rachètent volontiers le surplus.",
       "A hundred fish. The Counters gladly buy the surplus."), icon=M + 'tropical_fish'),
]
GRID_PECHE = '''
. prise cuit sushi maitre
. . batons fishchips .
canne homard seau . .
. chat . . .
'''

# ---------------------------------------------------------------- la ruche
RUCHE = [
    q('vie_abe_fumee', '', 'p', M + 'campfire', ('La fumée', 'Smoke'),
      ("Un **feu de camp** placé sous un nid calme les abeilles : on récolte sans se faire piquer. Les nids sauvages sont dans les plaines fleuries et sous certains chênes.",
       "A **campfire** under a nest calms bees: harvest without stings. Wild nests are in flowery plains and under some oaks.")),
    q('vie_abe_fleurs', 'vie_abe_fumee', 'p', [it(M + 'poppy', 8), it(M + 'dandelion', 8)], ('Les fleurs', 'Flowers'),
      ("Les abeilles butinent les fleurs, puis rentrent remplir leur nid. Une fleur en main les attire et les fait se reproduire.",
       "Bees gather from flowers, then fill their nest. A held flower lures and breeds them.")),
    q('vie_abe_rayon', 'vie_abe_fumee', 'n', it(M + 'honeycomb', 9), ('Les rayons de miel', 'Honeycomb'),
      ("Quand le nid **dégouline**, des cisailles en tirent trois rayons.", "When a nest **drips**, shears take three combs from it.")),
    q('vie_abe_ruche', 'vie_abe_rayon', 'n', it(M + 'beehive', 3), ('Vos ruches', 'Your Hives'),
      ("Trois rayons entre six planches. Posez-les près des fleurs et des cultures, les abeilles adultes s'y installent.",
       "Three combs between six planks. Place them near flowers and crops for grown bees to move in.")),
    q('vie_abe_miel', 'vie_abe_ruche', 'p', it(M + 'honey_bottle', 16), ('Le miel', 'Honey'),
      ("Une fiole vide sur une ruche pleine. Le miel soigne le poison, se change en sucre et entre dans les plats.",
       "An empty bottle on a full hive. Honey cures poison, turns into sugar and goes into dishes.")),
    q('vie_abe_bougie', 'vie_abe_rayon', 'p', [it(M + 'candle', 4), it(M + 'honeycomb_block', 4)], ('Cire et bougies', 'Wax and Candles'),
      ("Rayon et fil : une bougie. La cire protège aussi le cuivre de l'oxydation.",
       "Comb and string: a candle. Wax also keeps copper from oxidising.")),
    q('vie_abe_bloc', 'vie_abe_miel', 'p', it(M + 'honey_block', 4), ('Le bloc de miel', 'Honey Block'),
      ("Quatre fioles. Il ralentit, amortit les chutes et colle comme le slime dans les machines à pistons.",
       "Four bottles. It slows, cushions falls and sticks like slime in piston machines.")),
    q('vie_abe_sucre', 'vie_abe_fleurs', 'p', it(M + 'bee_nest'), ('Déménager un nid', 'Move a Nest'),
      ("Une pioche ou une hache **Toucher de soie** emporte un nid avec ses abeilles. Faites-le de nuit ou après la fumée.",
       "A **Silk Touch** tool carries a nest with its bees. Do it at night or after smoking them.")),
    q('vie_abe_tarte', 'vie_abe_miel', 'p', it(fc('honeypie'), 4), ('La tarte au miel', 'Honey Pie'),
      ("Sucre, miel et pâte dans le moule : la récompense de l'apiculteur.", "Sugar, honey and dough in the bakeware: the beekeeper's reward.")),
    q('vie_abe_maitre', 'vie_abe_bloc vie_abe_tarte', 'n', give(M + 'honeycomb_block', 16), ('Le grand rucher', 'The Great Apiary'),
      ("Livrez seize blocs de rayons : plusieurs ruches qui tournent ensemble, au milieu de vos champs.",
       "Deliver sixteen honeycomb blocks: several hives working together among your fields.")),
]
GRID_RUCHE = '''
. fleurs sucre . . .
fumee . . . bloc maitre
. rayon ruche miel tarte .
. . bougie . . .
'''

# ---------------------------------------------------------------- faune skyzéenne
FAUNE = [
    q('vie_fau_debut', '', 'p', CHECK, ('La faune éveillée', 'Awakened Fauna'),
      ("Des créatures issues de la Rupture vivent à côté du bétail. Certaines se soignent et se cueillent, d'autres s'apprivoisent.",
       "Creatures born of the Rupture live beside the livestock. Some are harvested, others tamed."), icon=SB + 'seve_moss'),
    q('vie_fau_brouteur', 'vie_fau_debut', 'n', it(SB + 'seve_moss', 8), ('La mousse de sève', 'Sap Moss'),
      ("Le **brouteur de sève** des forêts se tond aux cisailles et repousse avec le temps. Ne le tuez pas : il ne laisse rien.",
       "The forest **sap grazer** can be sheared and regrows. Do not kill it: it drops nothing.")),
    q('vie_fau_scarabee', 'vie_fau_debut', 'n', it(SB + 'brass_chitin', 8), ('La chitine de laiton', 'Brass Chitin'),
      ("Les **scarabées de laiton** des plaines, savanes et badlands muent et laissent leur carapace.",
       "**Brass beetles** of plains, savannas and badlands moult and leave their shell behind.")),
    q('vie_fau_phalene', 'vie_fau_debut', 'n', it(SB + 'astral_dust', 8), ('La poussière astrale', 'Astral Dust'),
      ("Une **fiole vide** sur une phalène stellaire (plaines, forêts) recueille sa poussière. Laissez-lui quelques minutes avant de recommencer.",
       "An **empty bottle** on a star moth (plains, forests) collects its dust. Give it a few minutes before trying again.")),
    q('vie_fau_cristal', 'vie_fau_debut', 'p', it(SB + 'sap_crystal', 8), ('Le cristal de sève', 'Sap Crystal'),
      ("Il pousse dans des **géodes** sous terre. Il entre dans la friandise, le cœur d'éveil et les Terminaux du Réseau.",
       "It grows in underground **geodes**. It goes into the treat, the awakening core and Network terminals.")),
    q('vie_fau_friandise', 'vie_fau_brouteur vie_fau_phalene vie_fau_cristal', 'n', it(SB + 'sap_treat', 4), ('La friandise', 'Sap Treat'),
      ("Deux mousses, une poussière astrale et un cristal de sève. Les planeurs en raffolent.",
       "Two moss, one astral dust and a sap crystal. Gliders love it.")),
    q('vie_fau_planeur', 'vie_fau_friandise', 'g', it(SB + 'glider_harness'), ('Le planeur skyzéen', 'Sky Glider'),
      ("En **montagne**. Offrez des friandises jusqu'à l'apprivoiser, puis chevauchez-le pour planer. Le **harnais** le range et le transporte.",
       "In the **mountains**. Feed it treats until tamed, then ride it to glide. The **harness** stores and carries it.")),
    q('vie_fau_vol', 'vie_fau_planeur', 'p', CHECK, ('Premier vol', 'First Flight'),
      ("Rangez votre planeur dans le harnais posé sur lui, emportez-le, ressortez-le en hauteur. Cochez après votre premier vol.",
       "Store your glider in the harness, carry it along and release it up high. Tick after your first flight."), icon=SB + 'glider_harness'),
    q('vie_fau_coeur', 'vie_fau_scarabee vie_fau_phalene vie_fau_cristal', 'n', it(SB + 'awakening_core'), ("Le cœur d'éveil", 'Awakening Core'),
      ("Chitine, poussière astrale, **résidu de la Rupture** (sur les spectres), redstone et cristal.",
       "Chitin, astral dust, **rupture residue** (from wraiths), redstone and crystal.")),
    q('vie_fau_glaneur', 'vie_fau_coeur', 'n', CHECK, ('Le Glaneur', 'The Gleaner'),
      ("Rare, en plaine et en forêt. Offrez-lui un **cœur d'éveil** : il vous suit et ramasse les objets autour de lui. Cochez quand il est à vous.",
       "Rare, in plains and forests. Give it an **awakening core**: it follows you and picks up nearby items. Tick once it is yours."), icon=SB + 'awakening_core'),
]
GRID_FAUNE = '''
. brouteur . . .
. phalene friandise planeur vol
debut cristal . . .
. scarabee coeur glaneur .
'''

# ---------------------------------------------------------------- Mystical : les essences
ESSENCES = [
    q('vie_ess_prosperite', '', 'n', it(MA + 'prosperity_shard', 16), ('La Prospérité', 'Prosperity'),
      ("Le **minerai de prospérité** dort entre les hauteurs -60 et 24. Ses fragments fondent toute l'agriculture mystique.",
       "**Prosperity ore** lies between heights -60 and 24. Its shards found all of mystical agriculture.")),
    q('vie_ess_inferium', 'vie_ess_prosperite', 'p', it(MA + 'inferium_essence', 32), ("L'Inferium", 'Inferium'),
      ("Minerai (hauteurs -32 à 64) et créatures abattues laissent de l'**essence d'inferium**. La monnaie de base des cultures.",
       "Ore (heights -32 to 64) and slain creatures give **inferium essence**. The basic currency of crops.")),
    q('vie_ess_base', 'vie_ess_prosperite', 'p', it(MA + 'prosperity_seed_base', 4), ('La graine vierge', 'Seed Base'),
      ("Quatre fragments autour d'une graine de blé. Chaque graine de ressource part de cette base.",
       "Four shards around wheat seeds. Every resource seed starts from this base.")),
    q('vie_ess_graine', 'vie_ess_inferium', 'p', it(MA + 'inferium_seeds', 4), ("Graines d'inferium", 'Inferium Seeds'),
      ("Huit essences autour d'une graine de blé. Cultivées, elles rendent de l'essence sans plus creuser ni chasser.",
       "Eight essences around wheat seeds. Grown, they give essence without mining or hunting.")),
    q('vie_ess_terre', 'vie_ess_graine', 'p', it(MA + 'inferium_farmland', 16), ('La terre enrichie', 'Essence Farmland'),
      ("Une essence sur une terre labourée (en main ou à l'établi). Les cultures mystiques y donnent parfois une **seconde graine**.",
       "Use an essence on farmland, by hand or by crafting. Mystical crops there sometimes drop a **second seed**.")),
    q('vie_ess_can', 'vie_ess_graine', 'p', it(MA + 'watering_can'), ("L'arrosoir", 'Watering Can'),
      ("Fer, bol et poudre d'os. Remplissez-le sur une source, puis maintenez le clic sur les cultures : elles poussent plus vite.",
       "Iron, bowl and bone meal. Fill it on a water source, then hold click on crops to speed them up.")),
    q('vie_ess_cristal', 'vie_ess_inferium', 'p', it(MA + 'infusion_crystal'), ("Le cristal d'infusion", 'Infusion Crystal'),
      ("Fragments, essences et un diamant. Entouré de quatre essences, il en fait une du **rang supérieur**. Il s'use à force.",
       "Shards, essence and a diamond. Surrounded by four essences it makes one of the **next tier**. It wears out.")),
    q('vie_ess_prudentium', 'vie_ess_cristal', 'p', it(MA + 'prudentium_essence', 16), ('Le Prudentium', 'Prudentium'),
      ("Quatre inferium et le cristal. Rang 2 : charbon, animaux, teintures.", "Four inferium and the crystal. Tier 2: coal, animals, dyes.")),
    q('vie_ess_tertium', 'vie_ess_prudentium', 'n', it(MA + 'tertium_essence', 16), ('Le Tertium', 'Tertium'),
      ("Quatre prudentium et le cristal. Rang 3 : fer, cuivre, redstone, monstres courants.",
       "Four prudentium and the crystal. Tier 3: iron, copper, redstone, common monsters.")),
    q('vie_ess_imperium', 'vie_ess_tertium', 'n', it(MA + 'imperium_essence', 16), ("L'Imperium", 'Imperium'),
      ("Quatre tertium et le cristal. Rang 4 : or, lapis, Blaze, Enderman, End.",
       "Four tertium and the crystal. Tier 4: gold, lapis, Blaze, Enderman, End.")),
    q('vie_ess_supremium', 'vie_ess_imperium', 'g', it(MA + 'supremium_essence', 16), ('Le Supremium', 'Supremium'),
      ("Quatre imperium et le cristal. Rang 5 : diamant, émeraude, netherite.",
       "Four imperium and the crystal. Tier 5: diamond, emerald, netherite.")),
    q('vie_ess_autel', 'vie_ess_base vie_ess_inferium', 'g', [it(MA + 'infusion_altar'), it(MA + 'infusion_pedestal', 8)], ("L'autel d'infusion", 'Infusion Altar'),
      ("Pierre, laine rouge et or. Un autel et **huit piédestaux** (il montre leur place) ; déclenchez à la redstone ou au bâton mystique. Les graines de ressources naissent ici.",
       "Stone, red wool and gold. One altar and **eight pedestals** (it shows where); trigger with redstone or the wand. Resource seeds are born here.")),
    q('vie_ess_wand', 'vie_ess_autel', 'p', it(MA + 'wand'), ('Le bâton mystique', 'The Wand'),
      ("Un bâton, une pierre et une essence d'inferium. Clic sur l'autel pour lancer l'infusion.",
       "A stick, stone and inferium essence. Click the altar to start the infusion.")),
]
GRID_ESSENCES = '''
. inferium graine terre . . .
. . . can . . .
prosperite . cristal prudentium tertium imperium supremium
. base autel wand . . .
'''

# ---------------------------------------------------------------- Mystical : cultiver les ressources
RESSOURCES = [
    q('vie_res_fer', '', 'n', it(MA + 'iron_seeds'), ('Graine de fer', 'Iron Seeds'),
      ("À l'**autel d'infusion** : la graine vierge au centre, quatre lingots de fer et quatre essences de tertium autour. Le métal pousse enfin dans vos champs.",
       "At the **infusion altar**: seed base in the middle, four iron ingots and four tertium essences around. Metal now grows in your fields.")),
    q('vie_res_charbon', 'vie_res_fer', 'p', it(MA + 'coal_seeds'), ('Graine de charbon', 'Coal Seeds'),
      ("Même principe avec du charbon et du prudentium : combustible gratuit pour vos fours.",
       "Same idea with coal and prudentium: free fuel for your furnaces.")),
    q('vie_res_redstone', 'vie_res_fer', 'p', [it(MA + 'redstone_seeds'), it(MA + 'gold_seeds')], ('Redstone et or', 'Redstone and Gold'),
      ("La redstone demande du tertium, l'or de l'**imperium**. De quoi nourrir vos machines.",
       "Redstone needs tertium, gold needs **imperium**. Fodder for your machines.")),
    q('vie_res_diamant', 'vie_res_redstone', 'g', it(MA + 'diamond_seeds'), ('Graine de diamant', 'Diamond Seeds'),
      ("Quatre diamants et quatre essences de **supremium** autour de la graine vierge. Le diamant devient une récolte.",
       "Four diamonds and four **supremium** essences around the seed base. Diamonds become a harvest.")),
    q('vie_res_lingots', 'vie_res_charbon', 'p', it(MA + 'iron_essence', 32), ('La moisson de métal', 'Metal Harvest'),
      ("La culture rend de l'**essence de fer** ; huit en anneau à l'établi donnent six lingots.",
       "The crop gives **iron essence**; eight in a ring make six ingots.")),
    q('vie_res_fertile', 'vie_res_lingots', 'p', [it(MA + 'fertilized_essence', 4), it(MA + 'mystical_fertilizer', 4)], ("L'engrais mystique", 'Mystical Fertilizer'),
      ("Les cultures de ressources ignorent la poudre d'os. L'**essence fertile**, laissée par les récoltes, et l'engrais mystique les font pousser d'un coup.",
       "Resource crops ignore bone meal. **Fertilized essence**, dropped by harvests, and mystical fertilizer grow them at once.")),
    q('vie_res_accel', 'vie_res_lingots', 'p', it(MA + 'inferium_growth_accelerator', 3), ('Les accélérateurs', 'Accelerators'),
      ("Gemme d'inferium, pierres et essences. Empilés **sous** la terre labourée, ils accélèrent la plante au-dessus.",
       "Inferium gemstone, stone and essence. Stacked **under** farmland, they speed the plant above.")),
    q('vie_res_faux', '', 'p', it(MA + 'diamond_sickle'), ('La serpe', 'The Sickle'),
      ("Trois diamants et un bâton. Elle fauche les végétaux en zone ; la **faux** récolte les cultures mûres sans les déraciner.",
       "Three diamonds and a stick. It clears plants in an area; the **scythe** harvests ripe crops without uprooting them.")),
    q('vie_res_chassis', 'vie_res_faux', 'n', [it(MA + 'machine_frame'), it(MA + 'soulium_ingot', 2)], ('Châssis et soulium', 'Frame and Soulium'),
      ("Le minerai de soulium se trouve dans les veines de **pierre d'âme** du Nether ; fondu en poudre, puis allié à un lingot de prospérité. Le châssis porte toutes les machines.",
       "Soulium ore hides in **soulstone** veins of the Nether; smelt it to dust, then alloy it with a prosperity ingot. The frame carries every machine.")),
    q('vie_res_recolteur', 'vie_res_chassis', 'n', it(MA + 'harvester'), ('Le récolteur', 'Harvester'),
      ("Il moissonne et replante seul, à combustible. Votre champ mystique travaille pendant votre absence.",
       "It harvests and replants by itself on fuel. Your mystical field works while you are away.")),
    q('vie_res_retransfo', 'vie_res_chassis', 'p', it(MA + 'seed_reprocessor'), ('Le retransformateur', 'Seed Reprocessor'),
      ("Les graines en trop redeviennent de l'essence.", "Spare seeds turn back into essence.")),
    q('vie_res_dague', 'vie_res_chassis', 'p', [it(MA + 'soulium_dagger'), it(MA + 'soul_jar')], ('La dague et le bocal', 'Dagger and Jar'),
      ("Tuez avec la **dague en soulium**, un bocal à âmes sur vous : il se remplit d'âmes de la créature.",
       "Kill with the **soulium dagger** while carrying a soul jar: it fills with that creature's souls.")),
    q('vie_res_betes', 'vie_res_dague', 'n', [it(MA + 'cow_seeds'), it(MA + 'pig_seeds')], ('Graines de bêtes', 'Mob Seeds'),
      ("Graine vierge de **soulium**, bocaux pleins et prudentium à l'autel : cuir, viande et bien plus poussent en culture.",
       "**Soulium** seed base, full jars and prudentium at the altar: leather, meat and more grow as crops.")),
]
GRID_RESSOURCES = '''
. charbon lingots fertile . .
fer . . accel . .
. redstone diamant . . .
. . . . . .
faux chassis recolteur . . .
. . retransfo . . .
. . dague betes . .
'''

# ---------------------------------------------------------------- Mystical : l'éveil
EVEIL = [
    q('vie_eve_lingot', '', 'n', [it(MA + 'supremium_ingot', 8), it(MA + 'supremium_gemstone', 4)], ('Lingots et gemmes', 'Ingots and Gems'),
      ("Lingot de prospérité ou gemme de prospérité, plus deux essences de supremium. La matière de l'équipement final.",
       "A prosperity ingot or gemstone plus two supremium essences. The stuff of end-game gear.")),
    q('vie_eve_armure', 'vie_eve_lingot', 'g', [it(MA + 'supremium_helmet'), it(MA + 'supremium_chestplate')], ("L'armure suprême", 'Supremium Armor'),
      ("Chaque pièce améliore celle du rang d'en dessous (on part du diamant). Chacune offre un emplacement d'**augmentation**.",
       "Each piece upgrades the tier below (starting from diamond). Each has one **augment** slot.")),
    q('vie_eve_table', 'vie_eve_armure', 'n', it(MA + 'tinkering_table'), ('La table de bricolage', 'Tinkering Table'),
      ("Pierre et poudre de soulium. On y pose les augmentations sur outils et armures d'essence.",
       "Stone and soulium dust. This is where augments go onto essence gear.")),
    q('vie_eve_augment', 'vie_eve_table', 'n', it(MA + 'flight_augment'), ('Le vol', 'Flight Augment'),
      ("À l'autel d'infusion : une augmentation vierge, quatre **étoiles du Nether** et quatre essences de supremium. Posée sur le plastron, elle donne le vol.",
       "At the infusion altar: a blank augment, four **Nether stars** and four supremium essences. On the chestplate it grants flight.")),
    q('vie_eve_elements', '', 'n', [it(MA + 'air_essence', 10), it(MA + 'earth_essence', 10), it(MA + 'water_essence', 10), it(MA + 'fire_essence', 10)],
      ('Les quatre éléments', 'The Four Elements'),
      ("Des **agglomérats** d'air, de terre, d'eau et de feu se fabriquent à l'établi ; leurs graines en rendent l'essence. Dix de chaque pour l'éveil.",
       "Craft air, earth, water and fire **agglomeratio**; their seeds yield the essences. Ten of each for the awakening.")),
    q('vie_eve_autel', 'vie_eve_elements', 'n', [it(MA + 'awakening_altar'), it(MA + 'awakening_pedestal', 4), it(MA + 'essence_vessel', 4)], ("L'autel d'éveil", 'Awakening Altar'),
      ("Pierre d'âme, laine orange et or. Un autel, quatre piédestaux et quatre **réceptacles** d'essences élémentaires, déclenchés à la redstone.",
       "Soulstone, orange wool and gold. One altar, four pedestals and four elemental **vessels**, triggered by redstone.")),
    q('vie_eve_savoir', 'vie_eve_autel', 'g', it(MA + 'cognizant_dust', 4), ('La poudre du Savoir', 'Cognizant Dust'),
      ("Abattez un **Wither** ou le **Dragon** avec une arme d'essence enchantée de **Savoir Mystique**.",
       "Kill a **Wither** or the **Dragon** with an essence weapon enchanted with **Mystical Enlightenment**.")),
    q('vie_eve_eveille', 'vie_eve_savoir vie_eve_lingot', 'f', it(MA + 'awakened_supremium_ingot', 4), ('Supremium éveillé', 'Awakened Supremium'),
      ("À l'autel d'éveil : bloc de supremium, poudre du Savoir et les quatre éléments. Puis lingot de prospérité et deux essences éveillées. Le sommet des cultures.",
       "Awakening altar: supremium block, cognizant dust and the four elements. Then a prosperity ingot and two awakened essences. The summit of farming.")),
    q('vie_eve_insanium', 'vie_eve_eveille', 'n', it(AG + 'insanium_essence', 8), ("L'insanium", 'Insanium'),
      ("Un sixième rang : quatre supremium autour du cristal d'infusion.", "A sixth tier: four supremium around the infusion crystal.")),
    q('vie_eve_boss', 'vie_eve_insanium', 'p', [it(AG + 'withering_soul', 2), it(AG + 'dragon_scale', 4)], ('Trophées de boss', 'Boss Trophies'),
      ("L'**âme flétrie** tombe du Wither, l'**écaille** du Dragon. Il en faut pour les socles.",
       "The Wither drops a **withering soul**, the Dragon **scales**. The cruxes need them.")),
    q('vie_eve_crux', 'vie_eve_boss', 'g', [it(AG + 'nether_star_crux'), it(AG + 'dragon_egg_crux')], ('Les socles', 'Cruxes'),
      ("Insanium, trophées et bloc de diamant. Une culture de rang 6 ne pousse qu'avec son **socle** sous la terre labourée : étoiles du Nether et œufs de dragon deviennent des récoltes, sans seconde graine.",
       "Insanium, trophies and a diamond block. A tier 6 crop only grows with its **crux** under the farmland: Nether stars and dragon eggs then become harvests, without a second seed.")),
]
GRID_EVEIL = '''
lingot armure table augment . . .
. . . . . . .
elements autel savoir eveille insanium boss crux
'''

# ---------------------------------------------------------------- commerce
COMPTOIRS = [
    q('vie_com_debut', '', 'p', CHECK, ('Les Comptoirs', 'The Counters'),
      ("« Les Comptoirs ne dormaient jamais. » L'argent du Réseau, c'est l'**Éclat**. Le livre réunit Achats, Étals, Courrier et bien plus. /spawn ramène au Seuil.",
       "\"The Counters never slept.\" Network money is the **Éclat**. The book gathers shop, stalls, mail and more. /spawn takes you back."), icon=SB + 'coin_1'),
    q('vie_com_borne', 'vie_com_debut', 'p', ev('borne_used'), ('La Borne du Réseau', 'Network Terminal'),
      ("Votre compte, partout : déposez vos pièces, retirez des coupures, virez à un joueur. Servez-vous d'une **Borne** une fois.",
       "Your account anywhere: deposit coins, withdraw notes, pay a player. Use a **Terminal** once."), icon=SB + 'borne'),
    q('vie_com_vendre', 'vie_com_debut', 'n', ev('shop_sold', 5), ('Vendre au Comptoir', 'Sell at the Counter'),
      ("Avec /shop ou au Comptoir, vendez vos surplus de récoltes. Plus un article se vend, plus son **cours de rachat baisse**, puis il remonte : variez.",
       "With /shop or at the Counter, sell spare crops. The more an item sells, the more its **buyback price drops**, then recovers: diversify."), icon=SB + 'coin_10'),
    q('vie_com_acheter', 'vie_com_vendre', 'p', ev('shop_bought', 3), ('Acheter au Comptoir', 'Buy at the Counter'),
      ("Matériaux, agriculture, magie, tech, espace : le Comptoir vend ce qu'il vous manque. Certains articles exigent une réputation auprès d'un Ordre.",
       "Materials, farming, magic, tech, space: the Counter sells what you lack. Some items require reputation with an Order."), icon=M + 'emerald'),
    q('vie_com_etal_craft', 'vie_com_vendre', 'n', it(SB + 'stall'), ("L'Étal", 'The Stall'),
      ("Dalles de bois, lingot d'or, tonneau et alliage d'andésite. Posez un **coffre** contre lui : c'est sa réserve.",
       "Wooden slabs, gold ingot, barrel and andesite alloy. Put a **chest** against it: that is its stock.")),
    q('vie_com_etal', 'vie_com_etal_craft', 'g', ev('stall_opened'), ('Ouvrir boutique', 'Open for Business'),
      ("Ajoutez une offre à votre Étal, à vendre ou à racheter. Il commerce pendant votre absence et vous en rend compte au retour.",
       "Add an offer to your stall, to sell or to buy. It trades while you are away and reports when you return."), icon=SB + 'stall'),
    q('vie_com_troc', 'vie_com_debut', 'p', ev('trade_done'), ('Troc entre joueurs', 'Trading'),
      ("/trade ouvre un échange sûr avec un autre joueur : chacun valide avant que rien ne bouge.",
       "/trade opens a safe exchange with another player: both confirm before anything moves."), icon=M + 'emerald'),
    q('vie_com_courrier', 'vie_com_debut', 'p', CHECK, ('Le Relais postal', 'Post Relay'),
      ("/mail ou le bloc Relais : messages, objets en trop et demandes livrées vous y attendent. Vous pouvez aussi **demander un objet** qu'un autre joueur vous fournira. Cochez après l'avoir ouvert.",
       "/mail or the Relay block: messages, overflow items and deliveries wait there. You can also **request an item** for others to supply. Tick once opened."), icon=M + 'paper'),
    q('vie_com_tube', 'vie_com_acheter', 'p', [it('create:electron_tube', 2), it(SB + 'sap_crystal', 4)], ('Pièces de terminal', 'Terminal Parts'),
      ("Les terminaux veulent des tubes électroniques, des cristaux de sève (géodes) et des tôles de laiton (chapitres Create).",
       "Terminals need electron tubes (Create), sap crystals (geodes) and brass sheets (see the Create chapters).")),
    q('vie_com_terminal', 'vie_com_tube', 'n', [it(SB + 'terminal_commande'), it(SB + 'shipping_terminal')], ('Les terminaux', 'The Terminals'),
      ("Le **Terminal de commande** achète au Comptoir depuis chez vous, le **Terminal d'expédition** y vend. Un port se paie, selon la distance.",
       "The **order terminal** buys from the Counter from home, the **shipping terminal** sells. A fee applies, by distance.")),
    q('vie_com_messager', 'vie_com_terminal', 'g', ev('messenger_received'), ('Le Messager', 'The Messenger'),
      ("Passez commande : un petit automate volant l'apporte, comme au temps des Skyzer. Recevez votre première livraison.",
       "Place an order: a small flying automaton brings it, as in Skyzer times. Receive your first delivery."), icon=SB + 'terminal_commande'),
    q('vie_com_auto', 'vie_com_messager', 'f', [it(SB + 'auto_order_terminal'), it(SB + 'auto_shipping_terminal')], ('Commerce autonome', 'Self-Running Trade'),
      ("Un mécanisme de précision, un tube et un bloc de redstone en plus. Alimentés en énergie, ils achètent et expédient sans vous.",
       "Add a precision mechanism, a tube and a redstone block. Powered, they buy and ship without you.")),
]
GRID_COMPTOIRS = '''
. borne . . . . .
. vendre acheter tube terminal messager auto
debut . etal_craft etal . . .
. troc . . . . .
. courrier . . . . .
'''

# ---------------------------------------------------------------- contrats et routines
ORDRES = [
    q('vie_ord_debut', '', 'p', CHECK, ('Les trois Ordres', 'The Three Orders'),
      ("La **Sève**, l'**Engrenage** et les **Étoiles** affichent des Contrats chaque jour et chaque semaine : récolter, livrer, chasser, explorer. Onglet Contrats du livre ou Tableau des Contrats.",
       "**Sap**, **Gear** and **Stars** post daily and weekly contracts: harvest, deliver, hunt, explore. Book tab or Contract Board."), icon=SB + 'tableau_contrats'),
    q('vie_ord_jour', 'vie_ord_debut', 'p', ev('daily_claimed'), ('Le rendez-vous', 'Daily Reward'),
      ("La récompense de connexion se prend chaque jour, à l'Autel des récompenses ou depuis le livre. La série monte de jour en jour.",
       "Claim the login reward each day, at the reward altar or from the book. The streak grows."), icon=M + 'bread'),
    q('vie_ord_un', 'vie_ord_debut', 'n', ev('contract_done'), ('Premier Contrat', 'First Contract'),
      ("Remplissez un Contrat. Lisez « ce qui compte » : ramasser au sol ne compte jamais. Un changement gratuit par jour si l'un ne vous plaît pas.",
       "Complete a contract. Read what counts: picking up never does. One free reroll a day."), icon=SB + 'tableau_contrats'),
    q('vie_ord_dix', 'vie_ord_un', 'g', ev('contract_done', 10), ("L'homme des Ordres", 'Sworn to the Orders'),
      ("Dix Contrats. La **réputation** monte et débloque titres, particules, cadres et articles du Comptoir.",
       "Ten contracts. **Reputation** rises and unlocks titles, particles, frames and shop items."), icon=M + 'writable_book'),
    q('vie_ord_cinquante', 'vie_ord_dix', 'f', ev('contract_done', 50), ('Allié du Réseau', 'Ally of the Network'),
      ("Cinquante Contrats : les trois Ordres connaissent votre nom.", "Fifty contracts: all three Orders know your name."), icon=M + 'nether_star'),
    # commandes répétables des Comptoirs
    q('vie_ord_ble', 'vie_ord_debut', 'r', give(M + 'wheat', 64), ('Blé du jour', 'Daily Wheat'),
      ("Commande du Comptoir, renouvelée chaque jour : **64 blés**.", "A Counter order, renewed daily: **64 wheat**.")),
    q('vie_ord_pain', 'vie_ord_ble', 'r', give(M + 'bread', 32), ('La boulangerie', 'Bakery Order'),
      ("**32 pains** pour les voyageurs du Seuil.", "**32 bread** for travellers at the Threshold.")),
    q('vie_ord_fromage', 'vie_ord_pain', 'r', give(fc('cheese'), 16), ('La fromagerie', 'Cheese Order'),
      ("**16 fromages** de votre marmite.", "**16 cheese** from your pot.")),
    q('vie_ord_oeufs', 'vie_ord_debut', 'r', give(M + 'egg', 32), ('Des œufs frais', 'Fresh Eggs'),
      ("**32 œufs** du poulailler.", "**32 eggs** from the coop.")),
    q('vie_ord_laine', 'vie_ord_oeufs', 'r', give(M + 'white_wool', 32), ('La filature', 'Wool Order'),
      ("**32 laines** blanches pour les tisserands.", "**32 white wool** for the weavers.")),
    q('vie_ord_poisson', 'vie_ord_debut', 'r', give(M + 'cooked_cod', 24), ('La marée', 'Fish Order'),
      ("**24 morues** cuites.", "**24 cooked cod**.")),
    q('vie_ord_soupe', 'vie_ord_poisson', 'r', give(fc('potatosoup'), 8), ('La soupe du soir', 'Evening Soup'),
      ("**8 soupes** de pommes de terre pour les veilleurs.", "**8 potato soups** for the night watch.")),
    q('vie_ord_miel', 'vie_ord_debut', 'r', give(M + 'honeycomb', 16), ('La cire', 'Wax Order'),
      ("**16 rayons** de miel pour les lanternes.", "**16 honeycomb** for the lanterns.")),
    q('vie_ord_tarte', 'vie_ord_miel', 'r', give(fc('applepie'), 8), ('Les tartes', 'Pie Order'),
      ("**8 tartes** aux pommes pour la taverne.", "**8 apple pies** for the tavern.")),
    q('vie_ord_essence', 'vie_ord_dix', 'r', give(MA + 'inferium_essence', 64), ('Essence mystique', 'Essence Order'),
      ("**64 essences d'inferium**, pour les alchimistes de la Sève.", "**64 inferium essence** for the Sap alchemists.")),
]
GRID_ORDRES = '''
. jour . . . .
. un dix cinquante . .
. ble pain fromage . .
debut oeufs laine essence . .
. poisson soupe . . .
. miel tarte . . .
'''

# ---------------------------------------------------------------- équipages et domaines
DOMAINES = [
    q('vie_dom_debut', '', 'p', CHECK, ('Votre place', 'Your Place'),
      ("/sethome retient un lieu, /home vous y ramène, /rtp vous envoie au loin et /tpa vers un ami. Reste à protéger ce que vous bâtissez.",
       "/sethome marks a place, /home returns, /rtp sends you far and /tpa to a friend. Now protect what you build."), icon=M + 'compass'),
    q('vie_dom_balise_craft', 'vie_dom_debut', 'n', it(SB + 'domain_beacon'), ('La Balise', 'Domain Beacon'),
      ("Éclat d'améthyste, lingots de cuivre, bloc de lapis et cobblestone.", "Amethyst shard, copper ingots, lapis block and cobblestone.")),
    q('vie_dom_domaine', 'vie_dom_balise_craft', 'g', ev('domain_created'), ('Fonder un Domaine', 'Found a Domain'),
      ("Posez la Balise : **9 chunks** sont à vous, gratuitement. Personne d'autre n'y touche sans votre accord.",
       "Place the beacon: **9 chunks** are yours for free. Nobody else touches them without permission."), icon=SB + 'domain_beacon'),
    q('vie_dom_invites', 'vie_dom_domaine', 'p', CHECK, ('Les invités', 'Guests'),
      ("Dans l'onglet Domaine, donnez à un ami le droit de venir chez vous. Cochez une fois fait.",
       "In the Domain tab, give a friend the right to come in. Tick once done."), icon=M + 'oak_door'),
    q('vie_dom_grand', 'vie_dom_domaine', 'p', CHECK, ('Agrandir', 'Grow'),
      ("Onglet Domaine : cliquez ou glissez sur la carte pour acheter des terres voisines. Les terres achetées coûtent un **entretien** hebdomadaire. Cochez une fois lu.",
       "Domain tab: click or drag on the map to buy neighbouring land. Bought land costs a weekly **upkeep**. Tick once read."), icon=M + 'filled_map'),
    q('vie_dom_parcelle', 'vie_dom_grand', 'p', CHECK, ('Les Parcelles', 'Plots'),
      ("Découpez une **Parcelle** de votre terre pour la louer, la vendre ou la prêter. L'annuaire /stalls montre celles à prendre.",
       "Carve a **plot** from your land to rent, sell or lend. The /stalls directory lists what is available."), icon=M + 'oak_sign'),
    q('vie_dom_equipage', 'vie_dom_debut', 'g', ev('crew_joined'), ('Un Équipage', 'A Crew'),
      ("Onglet Équipage : **fondez** le vôtre (cela coûte des Éclats) ou répondez à une invitation. Huit membres au plus.",
       "Crew tab: **found** one (it costs Éclats) or accept an invitation. Eight members at most."), icon=M + 'white_banner'),
    q('vie_dom_caisse', 'vie_dom_equipage', 'n', CHECK, ('La Caisse', 'The Treasury'),
      ("La **Caisse** commune paie les terres et le changement de Contrat d'Équipage. Le Capitaine fixe les droits de chaque rang.",
       "The shared **treasury** pays for land and contract changes. The captain sets each rank's rights."), icon=SB + 'coin_50'),
    q('vie_dom_contrat', 'vie_dom_caisse', 'n', CHECK, ("Contrat d'Équipage", 'Crew Contract'),
      ("Chaque semaine, un Contrat collectif : chacun fait sa part, la récompense tombe dans la Caisse. Cochez après votre premier.",
       "Each week a shared contract: everyone does their part, the reward goes to the treasury. Tick after your first."), icon=SB + 'tableau_contrats'),
    q('vie_dom_alliance', 'vie_dom_contrat', 'p', CHECK, ('Les alliances', 'Alliances'),
      ("Les Équipages peuvent s'allier, et un Équipage peut tenir ses propres Domaines. Seul on va vite, ensemble on bâtit des cités.",
       "Crews can ally, and a crew can hold its own domains. Alone you go fast; together you build cities."), icon=M + 'blue_banner'),
]
GRID_DOMAINES = '''
. balise_craft domaine grand parcelle
debut . . invites .
. equipage caisse contrat alliance
'''

# ---------------------------------------------------------------- mémoire et ruines
MEMOIRE = [
    q('vie_mem_debut', '', 'p', CHECK, ('La mémoire perdue', 'Lost Memory'),
      ("Les Skyzer ont disparu en une nuit. Leurs **Ruines** et leurs pages racontent la Rupture. Le Tableau des rumeurs, à la taverne, indique où chercher.",
       "The Skyzer vanished overnight. Their **ruins** and pages tell of the Rupture. The tavern rumour board says where to look."), icon=SB + 'skyzer_stone'),
    q('vie_mem_ruine', 'vie_mem_debut', 'n', ev('ruin_found'), ('Trouver une Ruine', 'Find a Ruin'),
      ("Trois familles : Sève, Engrenage, Étoiles. Des **Sentinelles** les gardent encore. Approchez armé.",
       "Three families: Sap, Gear, Stars. **Sentinels** still guard them. Come armed."), icon=SB + 'skyzer_bricks'),
    q('vie_mem_rumeurs', 'vie_mem_debut', 'p', CHECK, ('Les rumeurs', 'Rumours'),
      ("Le **Tableau des rumeurs** de la taverne en propose chaque jour. Contre quelques Éclats, il donne le cap d'une Ruine inconnue. Cochez après l'avoir lu.",
       "The tavern **rumour board** offers some each day. For a few Éclats it gives the bearing of an unknown ruin. Tick once read."), icon=M + 'map'),
    q('vie_mem_fragment', 'vie_mem_debut', 'p', it(SB + 'codex_fragment'), ('Un fragment', 'A Fragment'),
      ("Les **fragments du Codex** dorment dans les coffres, bien plus souvent dans ceux des Ruines.",
       "**Codex fragments** lie in chests, far more often in ruin chests.")),
    q('vie_mem_lire', 'vie_mem_fragment', 'p', ev('codex_read'), ('Lire le Codex', 'Read the Codex'),
      ("Utilisez le fragment : la page rejoint l'onglet Codex du livre.", "Use the fragment: the page joins the book's Codex tab."), icon=SB + 'codex_fragment'),
    q('vie_mem_collection', 'vie_mem_lire', 'n', ev('codex_read', 10), ('Dix pages', 'Ten Pages'),
      ("Trois doublons s'échangent contre une page manquante. Une collection complète paie en Éclats, en titre ou cosmétique et en **Plan**.",
       "Three duplicates trade for a missing page. A full collection pays Éclats, a title or cosmetic and a **blueprint**."), icon=M + 'bookshelf'),
    q('vie_mem_archiviste', 'vie_mem_collection', 'n', ev('codex_read', 30), ("L'archiviste", 'The Archivist'),
      ("Trente pages lues. Vous en savez plus sur la Rupture que quiconque au Seuil.",
       "Thirty pages read. You know more of the Rupture than anyone at the Threshold."), icon=M + 'written_book'),
    q('vie_mem_restaurer', 'vie_mem_ruine', 'g', ev('ruin_restored'), ('Relever une Ruine', 'Restore a Ruin'),
      ("Abattez les Sentinelles jusqu'à la dernière : la Ruine se **restaure**. Parfois, un Héraut vient voir qui a osé.",
       "Slay every Sentinel: the ruin is **restored**. Sometimes a Herald comes to see who dared."), icon=SB + 'chiseled_skyzer_stone'),
    q('vie_mem_mini', 'vie_mem_restaurer', 'n', ev('mini_boss_defeated'), ('Les errants', 'The Wanderers'),
      ("Ronces de la Rupture, automates égarés, Héraut : abattez l'un de ces gardiens errants. Leurs reliques se portent en bijou.",
       "Rupture brambles, rogue automatons, the Herald: slay one of these wanderers. Their relics are worn as trinkets."), icon=SB + 'bramble_thorn'),
    q('vie_mem_ruines', 'vie_mem_restaurer', 'f', ev('ruin_restored', 10), ('Héritier des Skyzer', 'Skyzer Heir'),
      ("Dix Ruines relevées. Le ciel annelé attend la suite.", "Ten ruins restored. The ringed sky awaits what comes next."), icon=SB + 'chiseled_skyzer_stone'),
]
GRID_MEMOIRE = '''
. ruine restaurer mini .
debut rumeurs . ruines .
. fragment lire collection archiviste
'''

CHAPTERS = [
    chapter('vie_potager', 1, M + 'wheat', ('Le potager', 'The Kitchen Garden'),
            ("Labourer, semer, récolter.", "Till, sow, harvest."), POTAGER, GRID_POTAGER, 'vie_pot_', group='vie'),
    chapter('vie_jardins', 3, CR + 'shadedgarden', ('Les jardins sauvages', 'Wild Gardens'),
            ("Six climats, des dizaines de plantes.", "Six climates, dozens of plants."), JARDINS, GRID_JARDINS, 'vie_jar_', group='vie'),
    chapter('vie_vergers', 5, TR + 'apple_sapling', ('Les vergers', 'Orchards'),
            ("Fruits, noix et épices.", "Fruit, nuts and spices."), VERGERS, GRID_VERGERS, 'vie_ver_', group='vie'),
    chapter('vie_cuisine', 7, fc('pot'), ('La cuisine', 'The Kitchen'),
            ("Les ustensiles et les ingrédients de base.", "Tools and basic ingredients."), CUISINE, GRID_CUISINE, 'vie_cui_', group='vie'),
    chapter('vie_plats', 9, fc('stew'), ('Les grands plats', 'Great Dishes'),
            ("Du toast au festin.", "From toast to feast."), PLATS, GRID_PLATS, 'vie_pla_', group='vie'),
    chapter('vie_elevage', 11, M + 'hay_block', ("L'élevage", 'Husbandry'),
            ("Bétail et animaux sauvages.", "Livestock and wild animals."), ELEVAGE, GRID_ELEVAGE, 'vie_ele_', group='vie'),
    chapter('vie_peche', 13, M + 'fishing_rod', ('La pêche', 'Fishing'),
            ("De la ligne à l'assiette.", "From line to plate."), PECHE, GRID_PECHE, 'vie_pec_', group='vie'),
    chapter('vie_ruches', 15, M + 'beehive', ('Les ruches', 'Beekeeping'),
            ("Miel, cire et pollinisation.", "Honey, wax and pollination."), RUCHE, GRID_RUCHE, 'vie_abe_', group='vie'),
    chapter('vie_faune', 17, SB + 'sap_treat', ('La faune éveillée', 'Awakened Fauna'),
            ("Créatures skyzéennes à soigner et apprivoiser.", "Skyzer creatures to tend and tame."), FAUNE, GRID_FAUNE, 'vie_fau_', group='vie'),
    chapter('vie_essences', 19, MA + 'inferium_essence', ('Les essences', 'Essences'),
            ("Mystical Agriculture : de l'inferium au supremium.", "Mystical Agriculture: inferium to supremium."), ESSENCES, GRID_ESSENCES, 'vie_ess_', group='vie'),
    chapter('vie_ressources', 21, MA + 'iron_seeds', ('Cultiver le métal', 'Growing Metal'),
            ("Graines de ressources, machines et âmes.", "Resource seeds, machines and souls."), RESSOURCES, GRID_RESSOURCES, 'vie_res_', group='vie'),
    chapter('vie_eveil', 23, MA + 'awakening_altar', ("L'éveil", 'The Awakening'),
            ("Supremium éveillé, augmentations et rang 6.", "Awakened supremium, augments and tier 6."), EVEIL, GRID_EVEIL, 'vie_eve_', group='vie'),
    chapter('vie_comptoirs', 25, SB + 'stall', ('Les Comptoirs', 'The Counters'),
            ("Vendre, acheter, livrer.", "Sell, buy, deliver."), COMPTOIRS, GRID_COMPTOIRS, 'vie_com_', group='vie'),
    chapter('vie_ordres', 27, SB + 'tableau_contrats', ('Contrats et commandes', 'Contracts and Orders'),
            ("Les trois Ordres et les commandes du jour.", "The three Orders and daily requests."), ORDRES, GRID_ORDRES, 'vie_ord_', group='vie'),
    chapter('vie_domaines', 29, SB + 'domain_beacon', ('Domaines et Équipages', 'Domains and Crews'),
            ("S'installer, protéger, s'associer.", "Settle, protect, team up."), DOMAINES, GRID_DOMAINES, 'vie_dom_', group='vie'),
    chapter('vie_memoire', 31, SB + 'codex_fragment', ('Ruines et Codex', 'Ruins and Codex'),
            ("La mémoire des Skyzer.", "The memory of the Skyzer."), MEMOIRE, GRID_MEMOIRE, 'vie_mem_', group='vie'),
]
