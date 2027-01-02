from fiche import chapter, quest as q

_ORES = ('aluminum chromium copper fluorite gold halite lead lithium molybdenum monazite niter salt silver sulfur '
         'sylvite thorium tin titanium uranium vanadium').split()
SOURCES = (
    # minerais d'Electrodynamics : ils se minent, aucune recette
    ['electrodynamics:' + kind + name for name in _ORES for kind in ('ore', 'deepslateore', 'rawore')]
    # Solar Flux déclare ses recettes dans son code (org.zeith.solarflux.RecipesSF), pas en JSON
    + ['solarflux:' + n for n in
       ('mirror blazing_coating emerald_glass ender_glass blank_upgrade efficiency_upgrade capacity_upgrade '
        'transfer_rate_upgrade traversal_upgrade dispersive_upgrade block_charging_upgrade furnace_upgrade').split()]
    + ['solarflux:photovoltaic_cell_%d' % i for i in range(1, 7)]
    + ['solarflux:sp_%d' % i for i in range(1, 9)]
    # poudre de flux : redstone jetée sur de l'obsidienne posée au-dessus de la bedrock (info-bulle du mod)
    + ['fluxnetworks:flux_dust']
    # produits de machines dont l'entrée est un fluide ou un gaz, que le contrôle ne sait pas suivre
    + ['electrodynamics:plasticfibers', 'nuclearscience:yellowcake', 'mob_grinding_utils:solid_xp_mould_blank',
       'compactvoidminers:void_miner']  # le mineur : chaîne d'infusion Mekanism (types d'infusion)
    # produits sans recette JSON : centrifugeuse, retraitement, collisions, solidifieur d'XP
    + ['nuclearscience:uranium235', 'nuclearscience:uranium238', 'nuclearscience:plutonium239',
       'nuclearscience:cellantimattersmall', 'nuclearscience:celldarkmatter', 'mob_grinding_utils:solid_xp_baby']
)


def it(name, n=1):
    return ('item', name, n)


def ed(name):
    return 'electrodynamics:' + name


def ns(name):
    return 'nuclearscience:' + name


def vo(name):
    return 'voltaic:' + name


def mf(name):
    return 'mffs:' + name


def pg(name):
    return 'powergrid:' + name


def sf(name):
    return 'solarflux:' + name


def fx(name):
    return 'fluxnetworks:' + name


def cy(name):
    return 'cyclic:' + name


def iron(name):
    return 'ironfurnaces:' + name


def mr(name):
    return 'modularrouters:' + name


def pa(name):
    return 'packagedauto:' + name


def mg(name):
    return 'mob_grinding_utils:' + name


def oc(name):
    return 'oc2r:' + name


# ---------------------------------------------------------------- Electrodynamics : les fondations
FONDATIONS = [
    q('en_acier', '', 'n', it(ed('ingotsteel'), 16), ("L'acier d'abord", 'Steel First'),
      ("Toute l'électricité des Skyzer repose sur l'**acier** : passe des lingots de fer au **haut fourneau**. Il en faudra des piles entières.",
       "All Skyzer electricity rests on **steel**: run iron ingots through a **blast furnace**. You will need stacks of it.")),
    q('en_guide', 'en_acier', 'p', it(vo('guidebook')), ('Le manuel', 'The Guidebook'),
      ("Un livre et un lingot de cuivre : le manuel de **Voltaic** explique le courant, les tensions et chaque machine. Garde-le sur toi.",
       "A book and a copper ingot: the **Voltaic** guidebook explains current, voltage and every machine. Keep it close.")),
    q('en_plaque', 'en_acier', 'p', it(ed('platesteel'), 8), ("Les plaques d'acier", 'Steel Plates'),
      ("Quatre lingots d'acier donnent une plaque. Presque toutes les machines en réclament.",
       "Four steel ingots make a plate. Almost every machine asks for them.")),
    q('en_cle', 'en_acier', 'p', it(vo('wrench')), ('La clé Voltaic', 'Voltaic Wrench'),
      ("Quatre lingots d'acier. Elle oriente les machines et les démonte proprement.",
       "Four steel ingots. It rotates machines and takes them down cleanly.")),
    q('en_fil', 'en_acier', 'n', [it(ed('wirecopper'), 16), it(ed('wireinsulatedcopperblack'), 8)], ('Les câbles', 'Wires'),
      ("Deux lingots de cuivre font un fil nu, qui électrocute. Ajoute une **isolation** (laine ou cuir) : le fil devient sûr. Chaque fil a une intensité maximale, ne la dépasse pas.",
       "Two copper ingots make a bare wire, which shocks. Add **insulation** (wool or leather) and it is safe. Every wire has a maximum current: do not exceed it.")),
    q('en_bobine', 'en_fil', 'p', it(ed('coil'), 4), ('La bobine', 'Coil'),
      ("Un lingot de fer entouré de quatre fils de cuivre. Moteurs et transformateurs commencent ici.",
       "An iron ingot wrapped in four copper wires. Motors and transformers start here.")),
    q('en_moteur', 'en_bobine en_plaque', 'g', it(ed('motor'), 2), ('Le moteur', 'Motor'),
      ("Bobine, deux lingots d'acier, deux fils isolés. C'est la pièce qui fait bouger les générateurs et les machines.",
       "A coil, two steel ingots, two insulated wires. It is what makes generators and machines move.")),
    q('en_circuit', 'en_fil en_plaque', 'g', it(ed('circuitbasic'), 4), ('Le circuit de base', 'Basic Circuit'),
      ("Plaques d'acier, redstone et fils isolés. Le premier cerveau des machines électriques.",
       "Steel plates, redstone and insulated wire. The first brain of electric machines.")),
    q('en_thermo', 'en_plaque en_guide', 'n', it(ed('thermoelectricgenerator')), ('Courant de lave', 'Power from Lava'),
      ("Ta première source, celle que conseille le manuel : un **générateur thermoélectrique** avec de la **lave** collée à son dos.",
       "Your first power source, the one the guidebook advises: a **thermoelectric generator** with **lava** against its back.")),
    q('en_charbon', 'en_moteur en_thermo', 'n', it(ed('coalgenerator')), ('Le groupe à charbon', 'Coal Generator'),
      ("Un fourneau, un moteur et sept plaques. Il brûle du charbon et chauffe jusqu'à 2500 °C : bien plus musclé que la lave.",
       "A furnace, a motor and seven plates. It burns coal and heats up to 2500 °C: far stronger than lava.")),
    q('en_multimetre', 'en_circuit', 'p', it(ed('multimeter')), ('Le multimètre', 'Multimeter'),
      ("Clic droit sur un fil : tension, intensité, résistance, pertes et machine la plus fragile du réseau. Regarde-le avant de brancher.",
       "Right-click a wire: voltage, current, resistance, losses and the weakest machine on the grid. Check before you plug in.")),
    q('en_batterie', 'en_circuit', 'n', [it(ed('battery'), 6), it(ed('batterybox'))], ('La boîte à batteries', 'Battery Box'),
      ("Six batteries (étain, redstone, charbon) dans un coffret d'acier : le courant est stocké pour les pointes et la nuit. Elle accepte aussi le **FE** des autres mods.",
       "Six batteries (tin, redstone, coal) in a steel casing: power is stored for peaks and nights. It also takes other mods' **FE**.")),
]

# ---------------------------------------------------------------- Electrodynamics : le réseau
RESEAU = [
    q('en_reseau', 'en_bobine en_circuit', 'p', ('check',), ('Maîtriser le réseau', 'Master the Grid'),
      ("Avec des bobines, un circuit et de l'acier, tu peux aller plus loin : changer la tension, protéger tes lignes et produire sans carburant.",
       "With coils, a circuit and steel you can go further: change voltage, protect your lines and generate without fuel."),
      icon=ed('wireinsulatedgoldblack')),
    q('en_elevateur', 'en_reseau', 'n', [it(ed('upgradetransformer')), it(ed('downgradetransformer'))], ('Les transformateurs', 'Transformers'),
      ("Le premier double la tension, le second la divise par deux. Transporte en **haute tension** (moins de pertes), puis redescends près des machines. Nus, ils mordent : n'y touche pas.",
       "One doubles voltage, the other halves it. Carry power at **high voltage** (less loss), then step it down near machines. Bare ones bite: do not touch.")),
    q('en_relais', 'en_reseau', 'p', it(ed('relay')), ('Le relais', 'Relay'),
      ("Un signal de redstone coupe le courant, sans perte. Pratique pour arrêter un atelier à distance.",
       "A redstone signal cuts the power, with no loss. Handy to stop a workshop remotely.")),
    q('en_disjoncteur', 'en_relais', 'n', it(ed('circuitbreaker')), ('Le disjoncteur', 'Circuit Breaker'),
      ("Un relais qui s'ouvre **tout seul** quand la tension ou l'intensité menace un fil ou une machine. Il coûte un peu d'énergie et sauve des usines.",
       "A relay that opens **on its own** when voltage or current threatens a wire or machine. It costs a little power and saves factories.")),
    q('en_solaire', 'en_reseau', 'n', it(ed('solarpanel')), ('Le panneau solaire', 'Solar Panel'),
      ("Plaques solaires, circuits et fer. Les biomes chauds produisent davantage, la pluie moins.",
       "Solar plates, circuits and iron. Hot biomes produce more, rain less.")),
    q('en_eolienne', 'en_reseau', 'n', it(ed('windmill'), 2), ("L'éolienne", 'Windmill'),
      ("Engrenage de fer, moteur et plaques. Plus tu la poses haut, plus elle rend : le manuel donne son record tout en haut du monde.",
       "An iron gear, a motor and plates. The higher you place it, the better: the guidebook quotes its best at the top of the world.")),
    q('en_hydro', 'en_reseau', 'p', it(ed('hydroelectricgenerator'), 2), ('La turbine à eau', 'Hydro Generator'),
      ("Moteur, pistons et bois : pose-la contre une eau qui coule pour un courant gratuit.",
       "A motor, pistons and planks: set it against flowing water for free power.")),
    q('en_chargeur', 'en_elevateur', 'p', it(ed('chargerlv')), ('Le chargeur', 'Charger'),
      ("Il recharge outils et batteries. Choisis la **bonne tension** : un chargeur trop fort fait exploser l'objet, trop faible ne le remplit qu'en partie.",
       "It recharges tools and batteries. Match the **voltage**: too high explodes, too low only part-fills.")),
    q('en_transfo_plus', 'en_elevateur', 'n', it(ed('advancedupgradetransformer')), ('Rapport réglable', 'Tunable Ratio'),
      ("Le modèle Mk2 : rapport réglable dans l'interface et boîtier fermé qui n'électrocute plus. Il demande de l'acier inoxydable, voir le chapitre des alliages.",
       "The Mk2: ratio set in the GUI and a closed casing that no longer shocks. It needs stainless steel, see the alloys chapter.")),
    q('en_lithium', 'en_chargeur en_solaire', 'g', it(ed('lithiumbatterybox')), ('Le stockage lithium', 'Lithium Storage'),
      ("Des batteries au lithium (chimie avancée) dans un coffret d'inox et de fils d'or. La réserve d'une base sérieuse.",
       "Lithium batteries (advanced chemistry) in a stainless casing with gold wire. The reserve of a serious base.")),
]

# ---------------------------------------------------------------- Electrodynamics : l'usine
USINE = [
    q('en_atelier', 'en_moteur en_circuit', 'p', ('check',), ("L'usine électrique", 'The Electric Works'),
      ("Avec courant, moteurs et circuits, les machines travaillent à ta place : cuire, broyer, tréfiler. Améliore-les ensuite.",
       "With power, motors and circuits, machines work for you: smelt, grind, draw wire. Then upgrade them."),
      icon=ed('electricfurnace')),
    q('en_four', 'en_atelier', 'n', it(ed('electricfurnace')), ('Le four électrique', 'Electric Furnace'),
      ("Circuit, moteur et sept plaques : il cuit sans combustible.", "A circuit, a motor and seven plates: it smelts with no fuel.")),
    q('en_arc', 'en_four', 'p', it(ed('electricarcfurnace')), ("Le four à arc", 'Arc Furnace'),
      ("Le four électrique allié à un haut fourneau : la fonte à haute cadence.",
       "An electric furnace joined with a blast furnace: high-speed smelting.")),
    q('en_broyeur', 'en_atelier', 'n', it(ed('mineralgrinder')), ('Le broyeur', 'Mineral Grinder'),
      ("Engrenages de cuivre, moteur et circuit : les minerais sortent en **poudre**, plus généreuse à la cuisson.",
       "Copper gears, a motor and a circuit: ores come out as **dust**, more generous once smelted.")),
    q('en_concasseur', 'en_broyeur', 'n', it(ed('mineralcrusher')), ('Le concasseur', 'Mineral Crusher'),
      ("Il aplatit les lingots en plaques et casse les minerais de titane, de soufre ou de sel. Il lui faut un **circuit avancé**.",
       "It flattens ingots into plates and cracks titanium, sulfur or salt ores. It needs an **advanced circuit**.")),
    q('en_trefileuse', 'en_atelier', 'n', it(ed('wiremill')), ('La tréfileuse', 'Wire Mill'),
      ("Un seul lingot donne un fil, au lieu de deux à l'établi. Elle fait aussi la résistance de titane.",
       "One ingot gives one wire instead of two by hand. It also makes the titanium heat coil.")),
    q('en_amelio', 'en_atelier', 'p', it(vo('upgradebasicspeed')), ('Aller plus vite', 'Speed Upgrade'),
      ("Glisse-la dans une machine : elle va plus vite et consomme davantage. Maintiens Ctrl sur un emplacement pour voir ce qu'il accepte.",
       "Slip it into a machine: faster, and hungrier. Hold Ctrl over a slot to see what it accepts.")),
    q('en_entree', 'en_atelier', 'p', [it(vo('upgradeiteminput')), it(vo('upgradeitemoutput'))], ('Auto-alimentation', 'Auto Input/Output'),
      ("L'injecteur aspire les objets des coffres voisins, l'éjecteur y range le résultat. Accroupi + clic droit pour ajouter une direction.",
       "The injector pulls from nearby chests, the ejector pushes results back. Sneak + right-click to add a direction.")),
    q('en_pompe', 'en_arc en_concasseur', 'p', it(ed('electricpump')), ('La pompe', 'Electric Pump'),
      ("Moteur, piston et plaques : elle tire l'eau pour la chimie et le refroidissement.",
       "A motor, a piston and plates: it draws water for chemistry and cooling.")),
    q('en_cuve', 'en_trefileuse', 'p', it(ed('tanksteel'), 2), ('Les cuves', 'Steel Tanks'),
      ("Entrée par le haut, sortie par le bas. Empilées, la cuve du haut se déverse dans celle du dessous. Les tuyaux ne gardent rien en eux.",
       "In at the top, out at the bottom. Stacked, the upper tank drains into the lower. Pipes hold nothing.")),
]

# ---------------------------------------------------------------- Electrodynamics : les alliages
ALLIAGES = [
    q('en_circuit2', 'en_circuit', 'n', it(ed('circuitadvanced'), 4), ('Circuit avancé', 'Advanced Circuit'),
      ("Deux circuits de base, un diamant et du quartz. La clé des machines d'alliage et de chimie.",
       "Two basic circuits, a diamond and quartz. The key to alloying and chemistry machines.")),
    q('en_ceramique', 'en_circuit2', 'p', it(ed('ceramicplate'), 6), ('La céramique', 'Ceramics'),
      ("Argile, sable et eau donnent une pâte, cuite au four puis assemblée en plaques. Elle résiste au feu.",
       "Clay, sand and water make a paste, fired then pressed into plates. It resists fire.")),
    q('en_bronze', 'en_circuit2', 'p', it(ed('ingotbronze'), 12), ('Le bronze', 'Bronze'),
      ("Deux poudres de cuivre et une d'étain, puis au four. Engrenages de bronze : ils servent partout.",
       "Two copper dusts and one tin dust, then smelted. Bronze gears are used everywhere.")),
    q('en_elite', 'en_circuit2', 'g', it(ed('circuitelite'), 2), ("Circuit d'élite", 'Elite Circuit'),
      ("Des circuits avancés, six lingots d'or et un bloc de lapis. Le seuil des grandes machines.",
       "Advanced circuits, six gold ingots and a lapis block. The threshold of the great machines.")),
    q('en_resistance', 'en_bronze', 'p', it(ed('titaniumheatcoil')), ('La résistance', 'Titanium Heat Coil'),
      ("Neuf lingots de titane passés à la tréfileuse. Le titane vient de son minerai concassé en oxyde, puis du four à oxydation avec du sel.",
       "Nine titanium ingots through the wire mill. Titanium comes from crushed ore turned to oxide, then an oxidation furnace with salt.")),
    q('en_oxydation', 'en_elite', 'n', it(ed('oxidationfurnace')), ("Le four à oxydation", 'Oxidation Furnace'),
      ("Four électrique, moteur, engrenage d'acier : il produit l'aluminium, le titane, le chrome et les oxydes de la chimie.",
       "An electric furnace, a motor and a steel gear: it makes aluminium, titanium, chromium and the chemical oxides.")),
    q('en_alliage', 'en_elite en_ceramique en_resistance', 'g', it(ed('energizedalloyer')), ("La forge à alliages", 'Energized Alloyer'),
      ("Elle unit deux métaux : bronze plus vite, **inox** (chrome et acier), acier au vanadium. Elle laisse parfois du laitier.",
       "It joins two metals: faster bronze, **stainless** (chromium and steel), vanadium steel. It sometimes leaves slag.")),
    q('en_inox', 'en_alliage en_oxydation', 'n', it(ed('ingotstainlesssteel'), 8), ("L'acier inoxydable", 'Stainless Steel'),
      ("Chrome et acier dans la forge à alliages. Le chrome s'obtient au four à oxydation avec du carbonate de calcium.",
       "Chromium and steel in the alloyer. Chromium comes from the oxidation furnace with calcium carbonate.")),
    q('en_plastique', 'en_oxydation', 'p', it(ed('sheetplastic'), 4), ('Le plastique', 'Plastic'),
      ("De l'éthanol au mélangeur chimique, puis des fibres au cristallisoir, pressées au concasseur. Voir le chapitre de chimie.",
       "Ethanol in the chemical mixer, fibres in the crystallizer, pressed by the crusher. See the chemistry chapter.")),
    q('en_renforce', 'en_inox en_plastique', 'f', it(ed('reinforcedalloyer')), ('Forge renforcée', 'Reinforced Alloyer'),
      ("Avec plaques composites et inox, elle produit l'**acier HSLA**, le carbure de titane et les supraconducteurs.",
       "With composite plating and stainless, it makes **HSLA steel**, titanium carbide and superconductors.")),
    q('en_ultime', 'en_inox', 'n', it(ed('circuitultimate'), 2), ('Circuit ultime', 'Ultimate Circuit'),
      ("Circuits d'élite, poudre d'obsidienne et plaques. Le sommet de l'électronique Voltaic.",
       "Elite circuits, obsidian dust and plates. The peak of Voltaic electronics.")),
]

# ---------------------------------------------------------------- Electrodynamics : chimie
CHIMIE = [
    q('en_labo', 'en_alliage', 'p', ('check',), ('Le laboratoire', 'The Laboratory'),
      ("Fluides et gaz ouvrent l'éthanol, l'acide sulfurique et le plastique. Les gaz corrosifs détruisent les tuyaux en métal : garde un œil sur les pressions.",
       "Fluids and gases unlock ethanol, sulfuric acid and plastic. Corrosive gases eat metal pipes: watch your pressures."),
      icon=ed('canisterreinforced')),
    q('en_bidon', 'en_labo', 'p', it(ed('canisterreinforced')), ('La cartouche', 'Reinforced Canister'),
      ("Le seau de fer ne tient pas les acides. Cette cartouche (verre d'aluminium et inox) oui.",
       "An iron bucket cannot hold acids. This canister (aluminium glass and stainless) can.")),
    q('en_tuyaux', 'en_labo', 'p', [it(ed('pipecopper'), 8), it(ed('pipesteel'), 8)], ('Les tuyaux', 'Pipes'),
      ("Cuivre ou acier. Sans débouché ils ne transportent rien, et une machine n'accepte que les fluides qu'elle sait traiter.",
       "Copper or steel. With nowhere to go they move nothing, and a machine only accepts fluids it can process.")),
    q('en_fermenteur', 'en_labo', 'n', it(ed('fermentationplant')), ('La fermentation', 'Fermentation Plant'),
      ("Blé, canne, pommes de terre ou graines dans l'eau : il en sort de l'**éthanol**. Ta ferme devient un puits de carburant.",
       "Wheat, cane, potatoes or seeds in water give **ethanol**. Your farm becomes a fuel well.")),
    q('en_combustion', 'en_fermenteur en_tuyaux', 'n', it(ed('combustionchamber')), ('Moteur à éthanol', 'Combustion Chamber'),
      ("Chaudron, engrenages de fer, moteur et bobine : elle brûle l'éthanol ou l'hydrogène pour produire du courant.",
       "A cauldron, iron gears, a motor and a coil: it burns ethanol or hydrogen into power.")),
    q('en_electrolyse', 'en_tuyaux', 'n', it(ed('electrolyticseparator')), ("L'électrolyseur", 'Electrolytic Separator'),
      ("Il sépare l'eau en **hydrogène** et oxygène. L'hydrogène alimente le jetpack et le moteur.",
       "It splits water into **hydrogen** and oxygen. Hydrogen fuels the jetpack and the engine.")),
    q('en_melangeur', 'en_labo', 'g', it(ed('chemicalmixer')), ('Mélangeur chimique', 'Chemical Mixer'),
      ("Acide sulfurique, fluide hydraulique, polyéthylène : le mélangeur unit un fluide et une poudre.",
       "Sulfuric acid, hydraulic fluid, polyethylene: the mixer joins a fluid and a solid.")),
    q('en_cristal', 'en_melangeur', 'n', it(ed('chemicalcrystallizer')), ('Le cristallisoir', 'Crystallizer'),
      ("Il tire un solide d'un liquide : cristaux de métaux, fibres plastiques, obsidienne à partir de lave.",
       "It draws solids from liquids: metal crystals, plastic fibres, obsidian from lava.")),
    q('en_laveur', 'en_melangeur en_tuyaux', 'g', it(ed('mineralwasher')), ('Le laveur de minerai', 'Mineral Washer'),
      ("Minerai et acide sulfurique donnent des sulfates, que le cristallisoir change en cristaux : le meilleur rendement de minerai. Circuits ultimes requis.",
       "Ore and sulfuric acid make sulfates, crystallized into crystals: the best ore yield. Ultimate circuits required.")),
    q('en_compresseur', 'en_tuyaux', 'p', [it(ed('compressor')), it(ed('decompressor'))], ('Jouer la pression', 'Gas Pressure'),
      ("L'un double la pression d'un gaz, l'autre la divise. Les recettes ne produisent que des pressions en puissances de deux.",
       "One doubles gas pressure, the other halves it. Recipes only produce powers of two.")),
]

# ---------------------------------------------------------------- Electrodynamics : la carrière et l'équipement
CARRIERE = [
    q('en_carriere_depart', 'en_elite', 'p', ('check',), ('La grande carrière', 'The Quarry'),
      ("La carrière d'Electrodynamics creuse seule. Il faut du courant en **240 V**, de l'eau et des circuits d'élite : prépare-toi.",
       "The Electrodynamics quarry digs on its own. It needs **240 V**, water and elite circuits: get ready."),
      icon=ed('quarry')),
    q('en_balises', 'en_carriere_depart', 'p', it(ed('seismicmarker'), 4), ('Les balises', 'Seismic Markers'),
      ("Une aux quatre coins d'un rectangle (3x3 à 66x66). La redstone à côté affiche le contour.",
       "One at each corner of a ring (3x3 to 66x66). Redstone beside one shows the guide lines.")),
    q('en_relais_sism', 'en_balises', 'n', it(ed('seismicrelay')), ('Le relais sismique', 'Seismic Relay'),
      ("Posé contre une balise, à l'extérieur d'un coin : il enregistre le tracé et range les balises. Améthyste et circuit ultime.",
       "Placed outside a corner beside a marker: it records the ring and collects the markers. Amethyst and an ultimate circuit.")),
    q('en_carriere', 'en_relais_sism', 'g', it(ed('quarry')), ('La carrière', 'Quarry'),
      ("À gauche ou à droite du relais, tournée comme lui. Mets-lui une **tête de forage** ; en préparant le périmètre, elle détruit sans rien lâcher.",
       "Left or right of the relay, facing the same way. Give it a **drill head**; clearing the ring destroys blocks with no drops.")),
    q('en_moteur_complexe', 'en_carriere', 'p', it(ed('motorcomplex')), ('Le groupe moteur', 'Motor Complex'),
      ("De l'autre côté de la carrière, port vert contre port vert : il règle la vitesse et accepte les améliorations de vitesse.",
       "On the other side of the quarry, green port to green port: it sets the speed and takes speed upgrades.")),
    q('en_refroid', 'en_carriere', 'p', it(ed('coolantresavoir')), ('Le réservoir', 'Coolant Reservoir'),
      ("Sur le dessus de la carrière, toujours rempli d'eau : plus elle va vite, plus elle en boit.",
       "On top of the quarry, always full of water: the faster it runs, the more it drinks.")),
    q('en_logistique', 'en_carriere', 'p', it(ed('logisticalmanager')), ('Vider la carrière', 'Logistical Manager'),
      ("Devant la carrière avec un coffre contre lui : les blocs partent tout seuls et une tête de forage de rechange est réinstallée.",
       "In front of the quarry with a chest against it: loot is moved out and a spare drill head is fitted.")),
    q('en_foreuse', 'en_carriere_depart', 'n', it(ed('electricdrill')), ('La foreuse', 'Electric Drill'),
      ("Batterie, moteur et tête d'acier. Clic droit pour y mettre des améliorations (chance, toucher de soie) ; la touche d'échange de batterie la remplace.",
       "Battery, motor and steel head. Right-click to add upgrades (fortune, silk touch); the swap-battery key replaces it.")),
    q('en_scanner', 'en_carriere_depart', 'p', it(ed('seismicscanner')), ('Le scanner', 'Seismic Scanner'),
      ("Glisse un bloc dedans, puis accroupi + clic droit : il le cherche à 16 blocs autour de toi.",
       "Put a block in it, then sneak + right-click: it looks for it within 16 blocks.")),
    q('en_jetpack', 'en_carriere_depart', 'g', it(ed('jetpack')), ('Le jetpack', 'Jetpack'),
      ("Hydrogène à 1 atmosphère dans son réservoir (quatre au plus), quatre modes dont le vol stationnaire. Le reste se découvre à tes risques.",
       "Hydrogen at 1 atmosphere in its tank (four at most), four modes including hover. Beyond that, at your own risk.")),
]

# ---------------------------------------------------------------- Nuclear Science : matière et radiations
RADIATIONS = [
    q('en_atome', 'en_circuit2', 'p', ('check',), ("L'âge de l'atome", 'The Atomic Age'),
      ("Les Skyzer ont touché au cœur de la matière, et s'y sont brûlés. Protège-toi **avant** de manipuler l'uranium : les radiations tuent.",
       "The Skyzer touched the heart of matter and got burnt. Protect yourself **before** handling uranium: radiation kills."),
      icon=ns('geigercounter')),
    q('en_geiger', 'en_atome', 'n', it(ns('geigercounter')), ('Le compteur Geiger', 'Geiger Counter'),
      ("Il crépite quand tu es exposé et affiche la dose. Maintiens Ctrl sur un objet pour voir s'il est radioactif.",
       "It clicks when you are exposed and shows the dose. Hold Ctrl over an item to see if it is radioactive.")),
    q('en_hazmat', 'en_atome', 'g', [it(ns('hazmathelmet')), it(ns('hazmatplate')), it(ns('hazmatlegs')), it(ns('hazmatboots'))],
      ('La combinaison', 'Hazmat Suit'),
      ("Cuir, laine, plomb et circuit. Les quatre pièces te protègent et s'usent ; répare-les à l'enclume avant qu'elles cèdent.",
       "Leather, wool, lead and a circuit. The four pieces protect you and wear out; repair them at an anvil.")),
    q('en_blindage', 'en_geiger', 'p', it(ns('radiationshieldingbase'), 6), ('Le blindage', 'Shielding'),
      ("Céramique et plomb. Le blindage réduit la dose : monte-le sur **deux blocs de haut**, ton corps compte pour deux.",
       "Ceramic and lead. Shielding lowers the dose: build it **two blocks high**, your body counts twice.")),
    q('en_extracteur', 'en_geiger', 'n', it(ns('chemicalextractor')), ('L’extracteur', 'Chemical Extractor'),
      ("Avec de l'eau, il change l'uranium brut en **yellowcake** et remplit des cellules d'eau lourde puis de deutérium.",
       "With water it turns raw uranium into **yellowcake** and fills cells with heavy water, then deuterium.")),
    q('en_cellules', 'en_extracteur', 'p', it(ns('cellempty'), 8), ('Les cellules vides', 'Empty Cells'),
      ("Verre et étain. Elles recevront l'eau lourde, le tritium et bien pire.",
       "Glass and tin. They will hold heavy water, tritium and far worse.")),
    q('en_yellowcake', 'en_extracteur', 'n', it(ns('yellowcake'), 8), ('Le yellowcake', 'Yellowcake'),
      ("Le concentré d'uranium. La suite : le dissoudre dans l'acide fluorhydrique.",
       "Concentrated uranium. Next: dissolve it in hydrofluoric acid.")),
    q('en_bouilloire', 'en_yellowcake en_cellules', 'g', it(ns('nuclearboiler')), ('La chaudière atomique', 'Nuclear Boiler'),
      ("Yellowcake et acide fluorhydrique donnent l'**hexafluorure d'uranium**, un gaz. L'acide vient du mélangeur chimique, à partir de fluorine.",
       "Yellowcake and hydrofluoric acid give **uranium hexafluoride** gas. The acid comes from the chemical mixer and fluorite.")),
    q('en_centrifugeuse', 'en_bouilloire', 'g', it(ns('gascentrifuge')), ('La centrifugeuse', 'Gas Centrifuge'),
      ("Elle sépare le gaz en **U-235** (17,5 %) et **U-238** (82,5 %), avec un peu de déchets fissiles. La chaudière peut s'y déverser directement.",
       "It splits the gas into **U-235** (17.5%) and **U-238** (82.5%), plus some fissile waste. The boiler can feed it directly.")),
    q('en_uranium', 'en_centrifugeuse', 'n', [it(ns('uranium235'), 2), it(ns('uranium238'), 4)], ('Les isotopes', 'Isotopes'),
      ("De quoi façonner tes premiers barreaux de combustible. Rangés, ils irradient toujours : pense au blindage.",
       "Enough to shape your first fuel rods. Even stored they irradiate: remember shielding.")),
]

# ---------------------------------------------------------------- Nuclear Science : les réacteurs
REACTEURS = [
    q('en_turbine', 'en_uranium', 'n', it(ns('turbine'), 8), ('Les turbines', 'Steam Turbines'),
      ("Elles changent la vapeur en courant ; neuf en 3x3, un coup de clé au centre, font une grande turbine. Leur tension monte avec la chaleur : protège ton réseau.",
       "They turn steam into power; nine in a 3x3, wrenched at the centre, make a large turbine. Voltage rises with heat: protect the grid.")),
    q('en_coeur', 'en_turbine', 'g', it(ns('fissionreactorcore')), ('Le cœur à fission', 'Fission Reactor Core'),
      ("Noie-le dans un bassin de 5x5 sur 2 de haut (7x7 conseillé), couvre l'eau de turbines : la chaleur des barreaux fait le reste.",
       "Sink it in a 5x5 pool two deep (7x7 advised), cover the water with turbines: the rods' heat does the rest.")),
    q('en_barre', 'en_coeur', 'n', it(ns('fissioncontrolrod')), ('La barre de contrôle', 'Control Rod'),
      ("Sous le cœur : clic droit l'enfonce, accroupi + clic la retire. Au-delà de **1417 °C** le réacteur risque la fusion.",
       "Under the core: right-click pushes it in, sneak + click pulls it out. Above **1417 °C** the core may melt down.")),
    q('en_combustible', 'en_coeur', 'n', it(ns('fuelleuo2'), 4), ('Le combustible', 'Fuel Rods'),
      ("Six verres et trois U-238 (ou un mélange avec U-235 ou plutonium, plus chaud). Quatre barreaux dans le cœur.",
       "Six glass and three U-238 (or a hotter mix with U-235 or plutonium). Four rods in the core.")),
    q('en_retraitement', 'en_combustible', 'n', it(ns('fuelreprocessor')), ('Le retraitement', 'Fuel Reprocessor'),
      ("Les barreaux usés deviennent poussière fissile, puis plutonium et polonium. Rien ne se perd.",
       "Spent rods become fissile dust, then plutonium and polonium. Nothing is lost.")),
    q('en_radiogene', 'en_barre', 'p', it(ns('radioisotopegenerator')), ('Pile radioactive', 'Radioisotope Generator'),
      ("Pose-y un objet radioactif : sa chaleur seule produit du courant. Plus il rayonne, plus il donne.",
       "Put a radioactive item in it: its heat alone makes power. The hotter the source, the more you get.")),
    q('en_actinides', 'en_retraitement', 'p', it(ns('radioactiveprocessor')), ('Traiter les déchets', 'Radioactive Processor'),
      ("Il prépare l'oxyde de plutonium et la thorianite, combustibles des réacteurs suivants.",
       "It prepares plutonium oxide and thorianite, fuel for the next reactors.")),
    q('en_sel', 'en_retraitement en_actinides', 'g', [it(ns('msreactorcore')), it(ns('freezeplug')), it(ns('moltensaltsupplier'))],
      ('Réacteur à sels', 'Molten Salt Reactor'),
      ("Bouchon froid dessous, cœur dessus, alimentateur en face du port vert. Il brûle un sel fondu et **ne peut pas fondre**.",
       "Freeze plug below, core above, supplier facing the green port. It burns molten salt and **cannot melt down**.")),
    q('en_echangeur', 'en_sel', 'p', [it(ns('heatexchanger')), it(ns('moltensaltpipevanadiumsteelceramic'), 8)],
      ("L'échangeur", 'Heat Exchanger'),
      ("Le tuyau à sels porte la chaleur du cœur à l'échangeur, posé dans un bassin 5x5x2. Garde le tuyau court.",
       "The salt pipe carries core heat to the exchanger in a 5x5x2 pool. Keep the pipe short.")),
    q('en_fusion', 'en_sel', 'f', it(ns('fusionreactorcore')), ('La fusion', 'Fusion Reactor'),
      ("Deutérium et tritium (obtenu en laissant une cellule de deutérium dans le réacteur à fission), un plasma tenu par des électroaimants sous l'eau. Le plus grand courant du pack.",
       "Deuterium and tritium (made by leaving a deuterium cell in the fission core), plasma held by electromagnets under water. The biggest power in the pack.")),
]

# ---------------------------------------------------------------- Nuclear Science : les particules
PARTICULES = [
    q('en_electroaimant', 'en_ultime', 'n', it(ns('electromagnet'), 16), ('Les électroaimants', 'Electromagnets'),
      ("Plaques, moteur et plaques : ils guident les particules et retiennent le plasma. Il t'en faudra des dizaines.",
       "Plates, a motor and plates: they guide particles and hold plasma. You will need dozens.")),
    q('en_booster', 'en_electroaimant', 'n', it(ns('electromagneticbooster'), 4), ('Les accélérateurs', 'Boosters'),
      ("La particule gagne de la vitesse dans chaque accélérateur dans son sens et en perd dans les virages.",
       "A particle gains speed in each booster facing its way and loses some in corners.")),
    q('en_injecteur', 'en_booster', 'g', it(ns('particleinjector')), ("L'injecteur", 'Particle Injector'),
      ("Il transforme n'importe quelle matière en particule, à 960 V. Il en faut deux par collision, avec une cellule électromagnétique.",
       "It turns any matter into a particle at 960 V. Two are needed per collision, with an electromagnetic cell.")),
    q('en_cellule_em', 'en_electroaimant', 'p', it(ns('cellelectromagnetic'), 2), ('Cellules à champ', 'EM Cells'),
      ("Quatre bobines autour d'une cellule vide : elle capture le fruit de la collision.",
       "Four coils around an empty cell: it catches what the collision makes.")),
    q('en_cyclotron', 'en_injecteur', 'p', [it(ns('electromagneticswitch')), it(ns('electromagneticgateway'))],
      ("L'anneau", 'Cyclotron Ring'),
      ("En anneau : la porte ne laisse passer qu'à la vitesse réglée, l'aiguillage inverse une particule sur deux.",
       "In a ring: the gateway lets through only fast enough particles, the switch flips every other one.")),
    q('en_antimatiere', 'en_cellule_em en_injecteur', 'g', it(ns('cellantimattersmall')), ("L'antimatière", 'Antimatter'),
      ("Collision à plus de la moitié de la vitesse de la lumière : la chance d'antimatière grandit avec la vitesse.",
       "Collide above half light speed: the chance of antimatter grows with speed.")),
    q('en_matiere_noire', 'en_antimatiere en_cyclotron', 'f', it(ns('celldarkmatter')), ('La matière noire', 'Dark Matter'),
      ("Les deux particules au-dessus de **99,99 %** de la vitesse de la lumière : la matière noire est alors certaine.",
       "Both particles above **99.99%** of light speed: dark matter is then certain.")),
    q('en_tunnel', 'en_matiere_noire', 'n', it(ns('quantumcapacitor')), ('Réserve quantique', 'Quantum Capacitor'),
      ("Une réserve sans limite, partagée entre tes condensateurs de même fréquence. Elle sort en 1,92 kV.",
       "Unlimited storage shared by your capacitors on one frequency. It outputs at 1.92 kV.")),
    q('en_teleporteur', 'en_matiere_noire', 'n', it(ns('teleporter'), 2), ('Le téléporteur', 'Teleporter'),
      ("Aller simple : il en faut deux. Saisis les coordonnées ou importe-les d'une carte de fréquence.",
       "One way only: build two. Type coordinates or import them from a frequency card.")),
    q('en_assembleur', 'en_matiere_noire', 'f', it(ns('atomicassembler')), ("L'assembleur atomique", 'Atomic Assembler'),
      ("Entouré de cellules de matière noire, il **copie** un objet en cinq minutes, à 480 V. Coupe le courant et tout est perdu.",
       "Surrounded by dark matter cells it **copies** an item in five minutes at 480 V. Lose power and it is all gone.")),
]

# ---------------------------------------------------------------- MFFS
CHAMPS = [
    q('en_mf_acier', '', 'n', it(mf('steel_ingot'), 16), ("L'acier de champ", 'Field Steel'),
      ("Un lingot de fer et quatre charbons donnent un composé d'acier, à cuire. Les champs de force commencent là.",
       "An iron ingot and four coal make steel compound, then smelt it. Force fields start here.")),
    q('en_mf_matrice', 'en_mf_acier', 'n', it(mf('focus_matrix'), 12), ('La matrice', 'Focus Matrix'),
      ("Acier, redstone et un diamant. Elle compose les machines, les modes et les modules.",
       "Steel, redstone and a diamond. It makes up the machines, modes and modules.")),
    q('en_mf_fortron', 'en_mf_matrice', 'g', it(mf('coercion_deriver')), ('Le dériveur', 'Coercion Deriver'),
      ("Il change le FE en **Fortron** sur signal de redstone. Du lapis ou du quartz dans sa case le rend bien plus fécond.",
       "It turns FE into **Fortron** when redstone powered. Lapis or quartz in its slot boosts it greatly.")),
    q('en_mf_condensateur', 'en_mf_fortron', 'n', it(mf('fortron_capacitor')), ('Le condensateur', 'Fortron Capacitor'),
      ("Il stocke le Fortron et le distribue aux machines de même **fréquence** à moins de 15 blocs.",
       "It stores Fortron and feeds machines on the same **frequency** within 15 blocks.")),
    q('en_mf_carte', 'en_mf_fortron', 'p', it(mf('frequency_card')), ('La fréquence', 'Frequency Card'),
      ("Accroupi + clic droit pour tirer une fréquence, puis clic sur chaque machine à lier.",
       "Sneak + right-click to roll a frequency, then click each machine to link.")),
    q('en_mf_projecteur', 'en_mf_condensateur', 'g', it(mf('projector')), ('Le projecteur', 'Force Field Projector'),
      ("Alimenté en Fortron, doté d'un mode et activé par redstone, il dresse le champ.",
       "Fed Fortron, given a mode and powered by redstone, it raises the field.")),
    q('en_mf_mode', 'en_mf_projecteur', 'n', [it(mf('cube_mode')), it(mf('sphere_mode'))], ('Les formes', 'Field Shapes'),
      ("Cube ou sphère dans la case centrale. Le **mode sur mesure** va jusqu'à recopier une construction entière.",
       "Cube or sphere in the centre slot. The **custom mode** can even copy a whole build.")),
    q('en_mf_echelle', 'en_mf_projecteur', 'p', it(mf('scale_module'), 8), ('Agrandir', 'Scale Modules'),
      ("Chaque module agrandit le champ d'un bloc. Le coût en Fortron grimpe avec la taille, affiché en bas.",
       "Each module grows the field by one block. Fortron cost rises with size, shown below.")),
    q('en_mf_identite', 'en_mf_projecteur', 'n', [it(mf('biometric_identifier')), it(mf('id_card'))], ('Qui peut passer', 'Identity'),
      ("Assigne une carte à chaque joueur et coche **Warp** : il traverse en restant accroupi jusqu'au bout. Se relever dedans est mortel.",
       "Give each player a card and tick **Warp**: they cross while sneaking all the way. Standing up inside kills.")),
    q('en_mf_interdiction', 'en_mf_identite', 'f', it(mf('interdiction_matrix')), ("L'interdiction", 'Interdiction Matrix'),
      ("La zone interdite : avertissements, confiscation, ou pire selon ses modules. Autorise-toi d'abord à l'identifieur.",
       "The forbidden zone: warnings, confiscation or worse, depending on modules. Authorize yourself first.")),
]

# ---------------------------------------------------------------- Power Grid
POWERGRID = [
    q('en_pg_atelier', '', 'n', [it('create:mechanical_press'), it('create:mechanical_saw'), it('create:mechanical_mixer'), it('create:basin'), it('create:blaze_burner')],
      ("L'atelier d'abord", 'The Workshop First'),
      ("**Power Grid** branche un vrai réseau électrique sur Create. Il te faut d'abord la presse, la scie, le mélangeur, son bassin et un brûleur à Blaze.",
       "**Power Grid** adds a true electrical grid to Create. First you need the press, the saw, the mixer, its basin and a blaze burner.")),
    q('en_pg_assemblage', 'en_pg_carter', 'n',
      [it('create:mechanical_crafter'), it('create:deployer'), it('create:spout')],
      ("La chaîne d'assemblage", 'Assembly Line'),
      ("Les grosses pièces sortent du crafteur mécanique ou d'une chaîne : déployeur et bec verseur doivent être prêts.",
       "Big parts come from mechanical crafters or a line: have the deployer and spout ready.")),
    q('en_pg_toles', 'en_pg_atelier', 'p', [it('create:iron_sheet', 8), it('create:copper_sheet', 8), it(pg('zinc_sheet'), 8)],
      ('Les tôles du réseau', 'Grid Sheets'),
      ("Sous la presse : fer, cuivre et zinc en tôles. Toute l'installation en sort.",
       "Under the press: iron, copper and zinc into sheets. The whole installation comes from them.")),
    q('en_pg_fil', 'en_pg_toles', 'p', [it(pg('wire'), 16), it(pg('wire_connector'), 4)], ('Fils et poteaux', 'Wires and Poles'),
      ("La scie découpe une tôle de cuivre en fil. Les connecteurs portent les lignes. Le courant ne passe que si le circuit fait **une boucle**.",
       "A saw cuts copper sheet into wire. Connectors carry lines. Current only flows through a **closed loop**.")),
    q('en_pg_pile', 'en_pg_fil', 'p', it(pg('potato_battery'), 2), ('La pile patate', 'Potato Battery'),
      ("Une pomme de terre, du zinc et du cuivre : la plus modeste source du monde, parfaite pour comprendre.",
       "A potato, zinc and copper: the humblest source there is, perfect to learn with.")),
    q('en_pg_carter', 'en_pg_toles', 'n', it(pg('conductive_casing'), 8), ('Le carter conducteur', 'Conductive Casing'),
      ("Applique un lingot de zinc sur un carter d'andésite. Il entre dans presque tout l'appareillage.",
       "Apply a zinc ingot to andesite casing. It goes into nearly all the switchgear.")),
    q('en_pg_bobine', 'en_pg_fil', 'n', it(pg('copper_coil'), 8), ('Les bobines', 'Copper Coils'),
      ("Carton, bâton et quatre fils. Elles forment les enroulements des générateurs et des relais.",
       "Cardboard, a stick and four wires. They wind generators and relays.")),
    q('en_pg_jauges', 'en_pg_carter en_pg_bobine', 'p', [it(pg('voltage_gauge')), it(pg('current_gauge'))], ('Les cadrans', 'Gauges'),
      ("Tension en **parallèle**, intensité en **série**. Branchés à l'envers, ils grillent.",
       "Voltage gauge in **parallel**, current gauge in **series**. Wired wrong, they burn.")),
    q('en_pg_generateur', 'en_pg_bobine en_pg_assemblage', 'g',
      [it(pg('generator_clutch')), it(pg('generator_housing'), 2), it(pg('generator_induction_rotor')), it(pg('generator_commutator'))],
      ('Le générateur', 'Generator'),
      ("Rotor, collecteur et embrayage au centre, bobines sur des arbres autour : la rotation de Create devient courant. Il faut un courant d'excitation pour démarrer.",
       "Rotor, commutator and clutch in the middle, coils on shafts around: Create rotation becomes power. It needs excitation current to start.")),
    q('en_pg_protection', 'en_pg_jauges', 'p', [it(pg('lv_switch')), it(pg('fuse_holder'))], ('Couper et protéger', 'Switch and Fuse'),
      ("L'interrupteur ouvre la boucle ; le fusible grille avant tes appareils quand l'intensité dépasse.",
       "The switch opens the loop; the fuse burns before your gear when current runs high.")),
    q('en_pg_moteur', 'en_pg_generateur', 'g', it(pg('electric_motor')), ('Le moteur électrique', 'Electric Motor'),
      ("Au crafteur mécanique, avec deux **aimants**. Il refait de la rotation à partir du courant : la vitesse suit la tension.",
       "On mechanical crafters, with two **magnets**. It turns power back into rotation: speed follows voltage.")),
    q('en_pg_transfo', 'en_pg_generateur', 'n', it(pg('transformer_core'), 2), ('Les transformateurs', 'Transformer Cores'),
      ("Bobine un primaire et un secondaire au fil : le rapport des spires change la tension. Les longues lignes perdent moins en haute tension.",
       "Wind a primary and a secondary: the turn ratio changes voltage. Long lines lose less at high voltage.")),
    q('en_pg_batterie', 'en_pg_generateur', 'n', it(pg('battery'), 2), ("L'accumulateur", 'Grid Battery'),
      ("Il stocke le courant ; en se vidant, sa tension et sa résistance changent.",
       "It stores power; as it drains, its voltage and resistance shift.")),
    q('en_pg_solaire', 'en_pg_jauges en_pg_assemblage', 'n', it(pg('solar_panel'), 4), ('Panneaux Power Grid', 'Grid Solar Panels'),
      ("Assemblés à la chaîne. Ils veulent le soleil de face et sans obstacle, et rendent moins dans la chaleur du désert.",
       "Built by sequenced assembly. They want the sun head-on and unobstructed, and yield less in desert heat.")),
]

# ---------------------------------------------------------------- Solar Flux et Flux Networks
SOLAIRE = [
    q('en_sf_miroir', '', 'p', it(sf('mirror'), 8), ('Les miroirs', 'Mirrors'),
      ("Trois verres et un lingot de fer. La base de **Solar Flux**, l'énergie la plus simple du pack.",
       "Three glass and an iron ingot. The base of **Solar Flux**, the simplest power in the pack.")),
    q('en_sf_1', 'en_sf_miroir', 'n', it(sf('sp_1'), 8), ('Panneau I', 'Solar Panel I'),
      ("Miroirs, planches et redstone. Il produit du FE au soleil : colle-le à la machine.",
       "Mirrors, planks and redstone. It makes FE in sunlight: set it against the machine.")),
    q('en_sf_cellule', 'en_sf_miroir', 'p', it(sf('photovoltaic_cell_1'), 4), ('La cellule', 'Photovoltaic Cell'),
      ("Verre, lapis et miroirs. Les panneaux supérieurs en demandent de meilleures.",
       "Glass, lapis and mirrors. Higher panels ask for better ones.")),
    q('en_sf_2', 'en_sf_1', 'p', it(sf('sp_2')), ('Panneau II', 'Solar Panel II'),
      ("Huit panneaux I autour d'un piston : le même courant, sur un seul bloc.",
       "Eight Panel I around a piston: the same power in one block.")),
    q('en_sf_3', 'en_sf_2 en_sf_cellule', 'n', it(sf('sp_3')), ('Panneau III', 'Solar Panel III'),
      ("Panneaux II, cellules I et bloc de fer. Chaque palier suit ce schéma avec de meilleures cellules.",
       "Panel II, cell I and an iron block. Each tier follows this pattern with better cells.")),
    q('en_sf_ameliore', 'en_sf_cellule', 'p', [it(sf('blank_upgrade')), it(sf('efficiency_upgrade')), it(sf('transfer_rate_upgrade'))],
      ('Les améliorations', 'Panel Upgrades'),
      ("Ébauche (pierre et miroir), puis rendement ou débit. À insérer dans l'interface d'un panneau.",
       "A blank (cobblestone and mirror), then efficiency or transfer. Slot them into a panel.")),
    q('en_sf_5', 'en_sf_3', 'g', it(sf('sp_5')), ('Panneau V', 'Solar Panel V'),
      ("Avec la cellule III (poudre lumineuse et obsidienne) et l'or. Passe d'abord par le panneau IV.",
       "With cell III (glowstone dust and obsidian) and gold. Go through Panel IV first.")),
    q('en_sf_8', 'en_sf_5', 'f', it(sf('sp_8')), ('Panneau VIII', 'Solar Panel VIII'),
      ("La plus haute marche : émeraude, verre de l'Ender, cellules VI. Le soleil des Skyzer en un bloc.",
       "The top rung: emerald, ender glass, cell VI. The Skyzer sun in one block.")),
    q('en_fx_poudre', 'en_sf_1', 'n', it(fx('flux_dust'), 32), ('La poudre de flux', 'Flux Dust'),
      ("Pose de l'**obsidienne** deux blocs au-dessus de la **bedrock**, jette de la redstone entre les deux et frappe l'obsidienne d'un clic gauche : la redstone devient flux.",
       "Put **obsidian** two blocks above **bedrock**, throw redstone in between and left-click the obsidian: redstone becomes flux.")),
    q('en_fx_coeur', 'en_fx_poudre', 'n', it(fx('flux_core'), 8), ('Les noyaux de flux', 'Flux Core'),
      ("Poudre, obsidienne et œil de l'Ender. Le cœur de tout le réseau sans fil.",
       "Dust, obsidian and an eye of ender. The heart of the wireless network.")),
    q('en_fx_prise', 'en_fx_coeur', 'g', [it(fx('flux_plug')), it(fx('flux_point'))], ('Prise et point', 'Plug and Point'),
      ("La **prise** avale le courant de son voisin ; le **point** le rend ailleurs. Même réseau, créé dans leur interface : plus un seul câble.",
       "The **plug** takes power from its neighbour; the **point** gives it back elsewhere. Same network, set in their GUI: no cables.")),
    q('en_fx_stockage', 'en_fx_coeur', 'p', it(fx('basic_flux_storage')), ('Le stock de flux', 'Flux Storage'),
      ("Blocs de flux et vitres : une réserve pour tout le réseau, améliorable deux fois.",
       "Flux blocks and panes: a reserve for the whole network, upgradable twice.")),
    q('en_fx_controleur', 'en_fx_prise', 'n', [it(fx('flux_controller')), it(fx('flux_configurator'))], ('La recharge sans fil', 'Wireless Charging'),
      ("Le contrôleur recharge à distance ce que tu portes ; le configurateur copie les réglages d'un appareil à l'autre.",
       "The controller charges what you carry from afar; the configurator copies settings between devices.")),
]

# ---------------------------------------------------------------- Cyclic : l'automatisation
CYCLIC = [
    q('en_cy_generateur', '', 'n', it(cy('generator_fuel')), ("Le brûleur Cyclic", 'Fuel Generator'),
      ("Blocs de charbon et pistons : il brûle n'importe quel combustible de four pour donner du FE.",
       "Coal blocks and pistons: it burns any furnace fuel into FE.")),
    q('en_cy_tuyaux', 'en_cy_generateur', 'p', [it(cy('energy_pipe'), 8), it(cy('item_pipe'), 8), it(cy('cable_wrench'))],
      ('Tuyaux et clé', 'Pipes and Wrench'),
      ("Énergie, objets, fluides : un tuyau pour chacun. La clé à câbles fait aspirer une face ; accroupi, elle la bloque.",
       "Energy, items, fluids: a pipe for each. The cable wrench makes a side extract; sneaking blocks it.")),
    q('en_cy_broyeur', 'en_cy_generateur', 'p', it(cy('crusher')), ('Broyeur Cyclic', 'Cyclic Crusher'),
      ("Il réduit les matériaux et démonte des composants contre du FE.",
       "It grinds materials and breaks down components for FE.")),
    q('en_cy_solidifieur', 'en_cy_generateur', 'g', it(cy('solidifier')), ('Le solidifieur', 'Solidifier'),
      ("Il coule un fluide en objet. C'est **lui seul** qui fabrique les gemmes d'ambre et d'obsidienne de Cyclic.",
       "It casts fluid into items. It **alone** makes Cyclic's amber and obsidian gems.")),
    q('en_cy_fondeur', 'en_cy_generateur', 'p', it(cy('melter')), ('Le fondeur', 'Melter'),
      ("Il fait fondre certains objets en fluide, à donner au solidifieur.",
       "It melts some items into fluid, to feed the solidifier.")),
    q('en_cy_ambre', 'en_cy_solidifieur en_cy_fondeur', 'n', it(cy('gem_amber'), 4), ("La gemme d'ambre", 'Amber Gem'),
      ("Boule de feu, redstone et bloc de magma au solidifieur. La porte des machines avancées et des charmes.",
       "A fire charge, redstone and magma block in the solidifier. The gate to advanced machines and charms.")),
    q('en_cy_crafteur', 'en_cy_ambre', 'n', it(cy('crafter')), ('Le crafteur 3x3', 'Crafter'),
      ("Il fabrique tout seul une recette d'établi tant qu'il a ressources et courant.",
       "It repeats a crafting-table recipe while it has parts and power.")),
    q('en_cy_recolteur', 'en_cy_ambre', 'n', [it(cy('harvester')), it(cy('forester'))], ('Récolter et reboiser', 'Harvester and Forester'),
      ("Le moissonneur récolte en douceur, le forestier change des pousses en bois. Nourris-les en FE.",
       "The harvester reaps gently, the forester turns saplings into wood. Feed them FE.")),
    q('en_cy_collecteur', 'en_cy_tuyaux', 'p', [it(cy('collector')), it(cy('trash'))], ('Ramasser et jeter', 'Collector and Trash'),
      ("Le collecteur ramasse les objets autour de lui ; la poubelle détruit ce qu'on y pousse.",
       "The collector picks up nearby items; the trash destroys what is piped in.")),
    q('en_cy_utilisateur', 'en_cy_tuyaux', 'p', [it(cy('user')), it(cy('placer')), it(cy('breaker'))], ('Les mains mécaniques', 'Mechanical Hands'),
      ("L'un fait un clic droit avec un objet, l'autre pose des blocs, le dernier les casse.",
       "One right-clicks with an item, one places blocks, one breaks them.")),
    q('en_cy_obsidienne', 'en_cy_ambre', 'n', it(cy('gem_obsidian'), 2), ("La gemme d'obsidienne", 'Obsidian Gem'),
      ("Ambre, émeraude (ou obsidienne et rose de wither) au solidifieur. Elle ouvre les machines de prestige.",
       "Amber with emerald (or obsidian and a wither rose) in the solidifier. It unlocks the prestige machines.")),
    q('en_cy_enclume', 'en_cy_obsidienne', 'p', [it(cy('anvil')), it(cy('disenchanter'))], ('Réparer et séparer', 'Anvil and Disenchanter'),
      ("L'enclume répare contre du FE ; le désenchanteur transfère les enchantements sur des livres.",
       "The anvil repairs for FE; the disenchanter moves enchantments onto books.")),
    q('en_cy_defaire', 'en_cy_obsidienne', 'g', it(cy('uncrafter')), ('Défaire', 'Uncrafter'),
      ("Il rend les ingrédients de la plupart des recettes. Les erreurs deviennent réparables.",
       "It gives back the ingredients of most recipes. Mistakes become fixable.")),
]

# ---------------------------------------------------------------- Iron Furnaces et Void Miners
FOURNEAUX = [
    q('en_if_fer', '', 'p', it(iron('iron_furnace')), ('Le four de fer', 'Iron Furnace'),
      ("Huit lingots de fer autour d'un four : plus rapide que la pierre.", "Eight iron ingots around a furnace: faster than stone.")),
    q('en_if_or', 'en_if_fer', 'p', it(iron('gold_furnace')), ("Le four d'or", 'Golden Furnace'),
      ("L'or entoure le four de fer. Accroupi + clic avec une **amélioration** évolue un four déjà posé.",
       "Gold wraps the iron furnace. Sneak + click with an **upgrade** evolves a placed furnace.")),
    q('en_if_diamant', 'en_if_or', 'n', it(iron('diamond_furnace')), ('Le four de diamant', 'Diamond Furnace'),
      ("Diamants, verre et le four d'or.", "Diamonds, glass and the golden furnace.")),
    q('en_if_obsidienne', 'en_if_diamant', 'n', it(iron('obsidian_furnace')), ("Four d'obsidienne", 'Obsidian Furnace'),
      ("Obsidienne et bâtons de Blaze.", "Obsidian and blaze rods.")),
    q('en_if_netherite', 'en_if_obsidienne', 'g', it(iron('netherite_furnace')), ('Four de netherite', 'Netherite Furnace'),
      ("Le sommet : netherite, crème de magma et sable des âmes.", "The summit: netherite, magma cream and soul sand.")),
    q('en_if_vitesse', 'en_if_fer', 'p', [it(iron('augment_speed')), it(iron('augment_fuel'))], ('Les augments', 'Augments'),
      ("Vitesse : deux fois plus vite pour deux fois plus de combustible. Économie : la chaleur dure deux fois plus, cuisson ralentie d'un quart.",
       "Speed: twice as fast for twice the fuel. Efficiency: fuel lasts twice as long, cooking slows by a quarter.")),
    q('en_if_usine', 'en_if_diamant', 'n', [it(iron('augment_factory')), it(iron('augment_generator'))], ('Usine ou générateur', 'Factory or Generator'),
      ("**Factory** : le four traite en usine au courant. **Generator** : sa chaleur devient FE et il ne cuit plus.",
       "**Factory**: a powered multi-slot furnace. **Generator**: its heat becomes FE and it stops smelting.")),
    q('en_if_chauffage', 'en_if_usine', 'p', [it(iron('heater')), it(iron('item_heater'))], ('Chauffer sans fil', 'Wireless Heat'),
      ("Lie le récepteur au transmetteur alimenté en FE, puis mets-le dans la case combustible d'un four de fer ou mieux.",
       "Bind the receiver to the FE-powered transmitter, then put it in the fuel slot of an iron furnace or better.")),
    q('en_if_cristal', 'en_if_diamant', 'p', it(iron('crystal_furnace')), ('Le four de cristal', 'Crystal Furnace'),
      ("Du verre et un œil de l'Ender autour du four de diamant. Il ouvre lui aussi la voie au four d'obsidienne.",
       "Glass and an eye of ender around the diamond furnace. It also leads to the obsidian furnace.")),
    q('en_vm_filtre', 'en_if_netherite', 'n', [it('compactvoidminers:blank_filter'), it('compactvoidminers:tag_filter_ingot')],
      ('Les filtres du vide', 'Void Filters'),
      ("Le filtre vierge demande des circuits et alliages ultimes de **Mekanism** ; un colorant choisit ce qu'il laisse passer (bleu, noir...).",
       "The blank filter needs **Mekanism** ultimate circuits and alloys; a dye chooses what it lets through.")),
    q('en_vm_mineur', 'en_vm_filtre', 'f', it('compactvoidminers:void_miner'), ('Mineur du vide', 'Void Miner'),
      ("Autour d'un mineur numérique Mekanism : il tire des ressources du néant tant qu'on l'alimente.",
       "Built around a Mekanism digital miner: it draws resources from the void while powered.")),
]

# ---------------------------------------------------------------- Modular Routers
ROUTEURS = [
    q('en_mr_routeur', '', 'n', it(mr('modular_router')), ('Le routeur', 'Modular Router'),
      ("Barreaux de fer, lingots et un module vierge. Seul il ne fait rien : ses **modules** lui donnent des gestes.",
       "Iron bars, ingots and a blank module. Alone it does nothing: **modules** give it actions.")),
    q('en_mr_module', 'en_mr_routeur', 'p', [it(mr('blank_module'), 4), it(mr('blank_upgrade'), 2)], ('Les ébauches', 'Blanks'),
      ("Pépites d'or, papier, redstone ou lapis. La base de tous les modules et améliorations.",
       "Gold nuggets, paper, redstone or lapis. The base of every module and upgrade.")),
    q('en_mr_tirer', 'en_mr_module', 'p', it(mr('puller_module_1')), ('Aspirer', 'Puller Module'),
      ("Avec un piston collant : il prend dans l'inventaire voisin.", "With a sticky piston: it takes from the next inventory.")),
    q('en_mr_envoyer', 'en_mr_module', 'p', it(mr('sender_module_1')), ('Envoyer', 'Sender Module'),
      ("Il expédie le contenu en ligne droite vers un inventaire visible.",
       "It ships items in a straight line to a visible inventory.")),
    q('en_mr_main', 'en_mr_module', 'n', [it(mr('activator_module')), it(mr('placer_module'))], ('Agir et poser', 'Activate and Place'),
      ("L'activateur clique comme un joueur ; le poseur installe des blocs.",
       "The activator clicks like a player; the placer sets blocks.")),
    q('en_mr_vitesse', 'en_mr_routeur', 'p', [it(mr('speed_upgrade'), 2), it(mr('stack_upgrade'), 2)], ('Plus vite, plus gros', 'Speed and Stack'),
      ("La vitesse raccourcit le cycle, l'empilement traite davantage d'objets à la fois.",
       "Speed shortens the cycle, stack moves more items at once.")),
    q('en_mr_sender2', 'en_mr_envoyer', 'n', it(mr('sender_module_2')), ('Sans ligne de vue', 'Sender Mk2'),
      ("Une perle de l'Ender : il atteint un inventaire proche même à travers les murs.",
       "An ender pearl: it reaches a nearby inventory through walls.")),
    q('en_mr_sender3', 'en_mr_sender2', 'g', it(mr('sender_module_3')), ('Entre les mondes', 'Sender Mk3'),
      ("Pierre de l'End et coffre de l'Ender : vers n'importe quelle dimension.",
       "End stone and an ender chest: to any dimension.")),
    q('en_mr_energie', 'en_mr_routeur', 'p', [it(mr('energy_upgrade')), it(mr('energy_output_module'))], ('Courant routé', 'Energy Modules'),
      ("La réserve d'énergie permet au routeur de pousser du FE vers ses voisins.",
       "An energy buffer lets the router push FE to its neighbours.")),
    q('en_mr_filtre', 'en_mr_routeur', 'p', [it(mr('bulk_item_filter')), it(mr('tag_filter'))], ('Les filtres', 'Filters'),
      ("Des listes longues, ou par étiquette : glisse-les dans le filtre d'un module.",
       "Long lists, or by tag: drop them into a module's filter.")),
    q('en_mr_joueur', 'en_mr_sender3', 'f', it(mr('player_module')), ('Le module joueur', 'Player Module'),
      ("Il échange à distance entre le routeur et **ton** inventaire. Un crâne de wither squelette le scelle.",
       "It moves items between the router and **your** inventory from afar. A wither skull seals it.")),
]

# ---------------------------------------------------------------- PackagedAuto
PAQUETS = [
    q('en_pa_composant', '', 'n', it(pa('package_component'), 6), ("L'emballage", 'Packaging Component'),
      ("Œil de l'Ender, planches et or. **PackagedAuto** met les ingrédients d'une recette en colis pour l'automatiser.",
       "Eye of ender, planks and gold. **PackagedAuto** wraps a recipe's ingredients into packages to automate it.")),
    q('en_pa_porteur', 'en_pa_composant', 'p', it(pa('recipe_holder'), 2), ('Porte-recettes', 'Recipe Holder'),
      ("La mémoire des recettes : jusqu'à vingt par porte-recettes.",
       "Recipe memory: up to twenty per holder.")),
    q('en_pa_encodeur', 'en_pa_porteur', 'n', it(pa('encoder')), ("L'encodeur", 'Recipe Encoder'),
      ("Choisis le type, place entrées et sorties, glisse le porteur et sauvegarde.",
       "Pick a type, set inputs and outputs, insert the holder and save.")),
    q('en_pa_emballeur', 'en_pa_encodeur', 'g', it(pa('packager')), ("L'emballeur", 'Packager'),
      ("Avec le porteur et du courant, il forme les colis et les éjecte dans l'inventaire voisin.",
       "Given the holder and power, it makes packages and ejects them into a neighbouring inventory.")),
    q('en_pa_deballeur', 'en_pa_emballeur', 'g', it(pa('unpackager')), ('Le déballeur', 'Unpackager'),
      ("Quand tous les colis d'une recette sont là, il les ouvre vers la machine. Le mode blocage évite d'engorger.",
       "Once a recipe's packages are all in, it opens them into the machine. Blocking mode avoids jams.")),
    q('en_pa_crafteur', 'en_pa_deballeur', 'f', it(pa('crafter')), ("L'atelier à colis", 'Package Crafter'),
      ("Le déballeur à côté lui envoie les recettes d'établi : il fabrique et éjecte, tant qu'il a du FE.",
       "The unpackager beside it sends crafting recipes: it crafts and ejects while it has FE.")),
    q('en_pa_extension', 'en_pa_emballeur', 'p', it(pa('packager_extension')), ("L'extension", 'Packager Extension'),
      ("Posée dans les 3x3x3 autour d'un emballeur, elle copie son travail : deux fois plus de colis.",
       "Placed within 3x3x3 of a packager, it copies its job: twice the packages.")),
    q('en_pa_distributeur', 'en_pa_deballeur', 'n', [it(pa('distributor')), it(pa('distributor_marker'), 4)], ('Placer précisément', 'Distributor'),
      ("Marque des inventaires puis range les marqueurs dans le distributeur : chaque ingrédient va à sa place.",
       "Mark inventories, put the markers in the distributor: each ingredient goes to its place.")),
    q('en_pa_mandataire', 'en_pa_crafteur', 'p', [it(pa('crafting_proxy')), it(pa('proxy_marker'))], ('Le mandataire', 'Crafting Proxy'),
      ("Il permet au déballeur d'envoyer à un atelier éloigné, désigné par un marqueur.",
       "It lets the unpackager feed a distant package crafter, chosen with a marker.")),
    q('en_pa_fluide', 'en_pa_emballeur', 'p', it(pa('fluid_package_filler')), ('Colis liquides', 'Fluid Filler'),
      ("Contre une cuve, avec un récipient modèle et une impulsion de redstone : un colis de fluide.",
       "Against a tank, with a template container and a redstone pulse: a fluid package.")),
]

# ---------------------------------------------------------------- Mob Grinding Utils
ELEVAGE = [
    q('en_mg_ecouvillon', '', 'p', it(mg('mob_swab')), ("La ferme à monstres", 'The Mob Farm'),
      ("Quand les monstres deviennent une ressource. Commence par l'écouvillon (bâton et laine) : il prélève l'ADN d'une créature.",
       "When monsters become a resource. Start with the swab (stick and wool): it collects a creature's DNA.")),
    q('en_mg_ventilo', 'en_mg_ecouvillon', 'n', it(mg('fan'), 2), ('Les ventilateurs', 'Mob Fans'),
      ("Ils poussent les créatures devant eux vers le lieu de mise à mort. Des améliorations l'élargissent.",
       "They push creatures toward the killing floor. Upgrades widen them.")),
    q('en_mg_tapis', 'en_mg_ecouvillon', 'p', it(mg('entity_conveyor'), 16), ('Le tapis roulant', 'Entity Conveyor'),
      ("Il emmène monstres et objets à l'horizontale. Les monstres peuvent aussi y apparaître.",
       "It carries mobs and items sideways. Mobs can also spawn on it.")),
    q('en_mg_pointes', 'en_mg_ecouvillon', 'n', it(mg('spikes'), 4), ('Les pointes de fer', 'Iron Spikes'),
      ("La mort simple : elles laissent aussi l'XP, mais ne comptent pas comme tes victimes.",
       "Simple death: XP still drops, but they are not counted as your kills.")),
    q('en_mg_broyeur', 'en_mg_pointes', 'g', it(mg('saw')), ('La scie à monstres', 'Mob Masher'),
      ("Diamants, épées et pointes. Ses victimes comptent comme **les tiennes** : butin de joueur.",
       "Diamonds, swords and spikes. Its victims count as **yours**: player loot.")),
    q('en_mg_lames', 'en_mg_broyeur', 'p', [it(mg('saw_upgrade_sharpness')), it(mg('saw_upgrade_looting'))], ('Lames améliorées', 'Masher Upgrades'),
      ("Tranchant, butin, feu, décapitation... chaque amélioration s'empile dans la scie.",
       "Sharpness, looting, fire, beheading... each upgrade stacks in the masher.")),
    q('en_mg_entonnoir', 'en_mg_ventilo en_mg_tapis', 'n', it(mg('absorption_hopper')), ('L’aspirateur', 'Absorption Hopper'),
      ("Il aspire objets et orbes d'XP dans un cube de 7, les range et envoie l'XP liquide dans les cuves.",
       "It sucks items and XP orbs in a 7-block cube, stores them and sends liquid XP to tanks.")),
    q('en_mg_cuve', 'en_mg_entonnoir', 'p', [it(mg('tank')), it(mg('xp_tap'))], ("Cuve et robinet", 'Tank and XP Tap'),
      ("La cuve garde l'XP liquide ; le robinet, sur son côté, la rend en orbes.",
       "The tank keeps liquid XP; the tap on its side turns it back into orbs.")),
    q('en_mg_solidifieur', 'en_mg_cuve', 'n', [it(mg('xpsolidifier')), it(mg('solid_xp_mould_blank'))], ("L'XP en bonbons", 'XP Solidifier'),
      ("Avec un moule (pépites d'or et XP), il change l'XP liquide en gelées comestibles.",
       "With a mould (gold nuggets and XP) it turns liquid XP into edible jellies.")),
    q('en_mg_spawner', 'en_mg_solidifieur', 'f', it(mg('entity_spawner')), ("L'invocateur", 'Entity Spawner'),
      ("Un œuf de créature dans la case du haut et des gelées d'XP comme combustible : il les fait apparaître sur 3x3.",
       "A spawn egg on top and XP jellies as fuel: it spawns them in a 3x3 area.")),
    q('en_mg_verre', 'en_mg_ecouvillon', 'p', [it(mg('tinted_glass'), 16), it(mg('ender_inhibitor_on'), 2)], ("Garder l'enclos", 'Keeping Them In'),
      ("Le verre teinté bloque la lumière et résiste au wither ; l'inhibiteur empêche les téléportations à 8 blocs.",
       "Tinted glass blocks light and resists the wither; the inhibitor stops teleporting within 8 blocks.")),
]

# ---------------------------------------------------------------- OC2R
ORDIS = [
    q('en_oc_transistor', '', 'n', it(oc('transistor'), 8), ('Le transistor', 'Transistor'),
      ("Fer, redstone et comparateur. **OC2R** apporte de vrais ordinateurs : tout commence par cette pièce.",
       "Iron, redstone and a comparator. **OC2R** brings real computers: it all starts here.")),
    q('en_oc_silicium', 'en_oc_transistor', 'n', it(oc('silicon_wafer'), 2), ('Le silicium', 'Silicon Wafers'),
      ("Sable et quartz donnent un mélange à cuire, trois siliciums une galette brute, à cuire encore.",
       "Sand and quartz make a blend to smelt; three silicon make a raw wafer, smelted again.")),
    q('en_oc_carte', 'en_oc_transistor', 'p', it(oc('circuit_board'), 4), ('La carte mère', 'Circuit Board'),
      ("Or, argile et transistor.", "Gold, clay and a transistor.")),
    q('en_oc_boitier', 'en_oc_carte', 'g', it(oc('computer')), ("L'ordinateur", 'Computer'),
      ("Le boîtier. Il ne démarre qu'avec processeur, mémoire, mémoire flash et du courant.",
       "The case. It only boots with a CPU, memory, flash memory and power.")),
    q('en_oc_cpu', 'en_oc_silicium en_oc_carte', 'n', [it(oc('cpu_tier_1')), it(oc('memory_small'), 3)], ('Cerveau et mémoire', 'CPU and Memory'),
      ("Un processeur et trois barrettes de mémoire vive, comme le conseille le manuel pour démarrer. Quatre rangs de processeur existent.",
       "A processor and three memory sticks, as the handbook advises to get started. There are four CPU tiers.")),
    q('en_oc_flash', 'en_oc_carte', 'p', [it(oc('flash_memory')), it(oc('wrench'))], ('Flash et tournevis', 'Flash and Scrench'),
      ("La mémoire flash neuve porte déjà le micrologiciel et un noyau **Linux**. Le tournevis ouvre l'inventaire des appareils et les démonte.",
       "New flash memory already carries the firmware and a **Linux** kernel. The scrench opens device inventories and dismantles them.")),
    q('en_oc_disque', 'en_oc_flash', 'p', it(oc('hard_drive_small')), ('Le disque dur', 'Hard Drive'),
      ("Fer et émeraudes. Passe ensuite le disque à l'établi avec le tournevis : il reçoit le système **Linux**, sans lequel le démarrage échoue.",
       "Iron and emeralds. Then craft the drive with the scrench: it gets the **Linux** system, without which booting fails.")),
    q('en_oc_manuel', 'en_oc_flash', 'p', it(oc('manual')), ("Le manuel", "Computerist's Book"),
      ("Un livre et le tournevis (qui n'est pas consommé). Toute la machine y est expliquée.",
       "A book and the scrench (not consumed). It explains the whole machine.")),
    q('en_oc_cable', 'en_oc_boitier', 'n', [it(oc('bus_cable'), 8), it(oc('bus_interface'), 4), it(oc('redstone_interface'))],
      ('Piloter le monde', 'Bus and Redstone'),
      ("Le câble de bus relie les appareils à l'ordinateur ; l'interface redstone lit et écrit les signaux.",
       "Bus cable connects devices to the computer; the redstone interface reads and writes signals.")),
    q('en_oc_reseau', 'en_oc_cable', 'p', [it(oc('network_interface_card')), it(oc('network_connector'), 2), it(oc('network_cable'), 8)],
      ('Le réseau', 'Networking'),
      ("Carte, connecteurs et câble : tes ordinateurs se parlent.", "Card, connectors and cable: your computers talk.")),
    q('en_oc_robot', 'en_oc_boitier en_oc_cpu', 'f', [it(oc('robot')), it(oc('block_operations_module')), it(oc('inventory_operations_module'))],
      ('Le robot', 'Robot'),
      ("Un ordinateur qui marche : avec ses modules il casse, pose et range pour toi.",
       "A walking computer: with its modules it breaks, places and stores for you.")),
    q('en_oc_ecran', 'en_oc_boitier', 'p', [it(oc('projector')), it(oc('keyboard'))], ('Écran géant', 'Projector'),
      ("Le projecteur affiche l'image sur un mur, le clavier permet d'y taper.",
       "The projector throws the screen on a wall, the keyboard types into it.")),
]


GRIDS = {}
GRIDS['energie_fondations'] = '''
. . . . bobine
. . . . multimetre
acier . fil circuit batterie moteur
. cle plaque
. guide . thermo . . charbon
'''
GRIDS['energie_reseau'] = '''
. relais disjoncteur
. . transfo_plus
. elevateur chargeur
reseau . solaire lithium
. eolienne hydro
'''
GRIDS['energie_usine'] = '''
. trefileuse cuve
atelier entree
. amelio broyeur . concasseur
. four arc . . pompe
'''
GRIDS['energie_alliages'] = '''
. ceramique
circuit2 bronze resistance alliage
. . elite oxydation inox ultime
. . . . plastique renforce
'''
GRIDS['energie_chimie'] = '''
. bidon cristal
labo melangeur . laveur compresseur
. fermenteur tuyaux electrolyse
. . . combustion
'''
GRIDS['energie_carriere'] = '''
. scanner
. foreuse . . refroid
carriere_depart balises relais_sism carriere logistique
. jetpack . . . moteur_complexe
'''
GRIDS['energie_radiations'] = '''
atome hazmat . cellules
. geiger extracteur yellowcake bouilloire centrifugeuse uranium
. . blindage
'''
GRIDS['energie_reacteurs'] = '''
turbine coeur combustible retraitement actinides . echangeur
. . barre radiogene . sel fusion
'''
GRIDS['energie_particules'] = '''
. booster injecteur cyclotron . tunnel
electroaimant cellule_em . antimatiere matiere_noire teleporteur
. . . . . assembleur
'''
GRIDS['energie_champs'] = '''
mf_acier mf_matrice mf_fortron . mf_carte mf_mode
. . . mf_condensateur mf_projecteur mf_identite mf_interdiction
. . . . . mf_echelle
'''
GRIDS['energie_powergrid'] = '''
. . . pg_pile . . pg_moteur
. . pg_fil pg_bobine . pg_generateur pg_batterie
. . . . pg_assemblage pg_solaire pg_transfo
pg_atelier pg_toles . pg_carter pg_jauges pg_protection
'''
GRIDS['energie_solaire'] = '''
. . fx_poudre fx_coeur fx_prise fx_controleur
. sf_1 sf_2 sf_3 fx_stockage
sf_miroir sf_cellule sf_ameliore . sf_5 sf_8
'''
GRIDS['energie_cyclic'] = '''
. cy_broyeur . cy_tuyaux cy_utilisateur
cy_generateur cy_fondeur . . cy_collecteur
. cy_solidifieur cy_ambre cy_recolteur
. . . cy_crafteur cy_enclume
. . . cy_obsidienne cy_defaire
'''
GRIDS['energie_fourneaux'] = '''
if_fer if_or . if_cristal
. if_vitesse if_diamant if_obsidienne if_netherite vm_filtre vm_mineur
. . . if_usine if_chauffage
'''
GRIDS['energie_routeurs'] = '''
. . mr_tirer
. mr_module mr_envoyer . mr_sender2 mr_sender3 mr_joueur
mr_routeur mr_vitesse mr_main
. mr_energie mr_filtre
'''
GRIDS['energie_paquets'] = '''
pa_composant . . . pa_extension
. pa_porteur pa_encodeur pa_emballeur pa_fluide pa_distributeur
. . . . pa_deballeur pa_crafteur pa_mandataire
'''
GRIDS['energie_monstres'] = '''
. mg_verre mg_pointes mg_broyeur mg_lames
mg_ecouvillon mg_tapis . . mg_solidifieur mg_spawner
. mg_ventilo mg_entonnoir mg_cuve
'''
GRIDS['energie_ordis'] = '''
. . . . oc_robot
. oc_transistor oc_silicium oc_cpu oc_cable oc_reseau
. . oc_carte oc_boitier oc_ecran
. . . oc_flash oc_manuel
. . . . oc_disque
'''

CHAPTERS = [
    chapter('energie_fondations', 40, 'electrodynamics:coil', ('Les fondations', 'Foundations'), ('Acier, fils et premiers watts.', 'Steel, wires and first watts.'),
            FONDATIONS, GRIDS['energie_fondations'], 'en_'),
    chapter('energie_reseau', 41, 'electrodynamics:upgradetransformer', ('Le réseau', 'The Grid'), ('Transporter, protéger, produire.', 'Carry, protect, generate.'),
            RESEAU, GRIDS['energie_reseau'], 'en_'),
    chapter('energie_usine', 42, 'electrodynamics:mineralgrinder', ("L'usine", 'The Works'), ('Des machines qui travaillent pour toi.', 'Machines that work for you.'),
            USINE, GRIDS['energie_usine'], 'en_'),
    chapter('energie_alliages', 43, 'electrodynamics:energizedalloyer', ('Les alliages', 'Alloys'), ('Circuits et métaux de pointe.', 'Circuits and advanced metals.'),
            ALLIAGES, GRIDS['energie_alliages'], 'en_'),
    chapter('energie_chimie', 44, 'electrodynamics:chemicalmixer', ('La chimie', 'Chemistry'), ('Fluides, gaz et carburants.', 'Fluids, gases and fuels.'),
            CHIMIE, GRIDS['energie_chimie'], 'en_'),
    chapter('energie_carriere', 45, 'electrodynamics:quarry', ('Carrière et outils', 'Quarry and Tools'), ('Creuser sans les mains.', 'Dig without hands.'),
            CARRIERE, GRIDS['energie_carriere'], 'en_'),
    chapter('energie_radiations', 46, 'nuclearscience:geigercounter', ('Uranium', 'Uranium'), ('Se protéger, puis enrichir.', 'Protect yourself, then enrich.'),
            RADIATIONS, GRIDS['energie_radiations'], 'en_'),
    chapter('energie_reacteurs', 47, 'nuclearscience:fissionreactorcore', ('Les réacteurs', 'Reactors'), ('Fission, sels fondus, fusion.', 'Fission, molten salt, fusion.'),
            REACTEURS, GRIDS['energie_reacteurs'], 'en_'),
    chapter('energie_particules', 48, 'nuclearscience:particleinjector', ('Les particules', 'Particles'), ('Antimatière et matière noire.', 'Antimatter and dark matter.'),
            PARTICULES, GRIDS['energie_particules'], 'en_'),
    chapter('energie_champs', 49, 'mffs:projector', ('Champs de force', 'Force Fields'), ('Protéger un Comptoir sans murs.', 'Guard a post without walls.'),
            CHAMPS, GRIDS['energie_champs'], 'en_'),
    chapter('energie_powergrid', 50, 'powergrid:conductive_casing', ('Power Grid', 'Power Grid'), ("L'électricité côté Create.", 'Electricity, the Create way.'),
            POWERGRID, GRIDS['energie_powergrid'], 'en_'),
    chapter('energie_solaire', 51, 'solarflux:sp_3', ('Soleil et flux', 'Sun and Flux'), ('Panneaux solaires et réseau sans fil.', 'Solar panels and a wireless grid.'),
            SOLAIRE, GRIDS['energie_solaire'], 'en_'),
    chapter('energie_cyclic', 52, 'cyclic:solidifier', ('Les mécanismes', 'Contraptions'), ("L'automatisation selon Cyclic.", 'Automation, Cyclic style.'),
            CYCLIC, GRIDS['energie_cyclic'], 'en_'),
    chapter('energie_fourneaux', 53, 'ironfurnaces:diamond_furnace', ('Fours et néant', 'Furnaces and Void'), ('Cuire plus vite, miner le vide.', 'Smelt faster, mine the void.'),
            FOURNEAUX, GRIDS['energie_fourneaux'], 'en_'),
    chapter('energie_routeurs', 54, 'modularrouters:modular_router', ('Les routeurs', 'Routers'), ('Un bloc, cent gestes.', 'One block, a hundred tasks.'),
            ROUTEURS, GRIDS['energie_routeurs'], 'en_'),
    chapter('energie_paquets', 55, 'packagedauto:packager', ('Les colis', 'Packages'), ('Automatiser les grandes recettes.', 'Automate big recipes.'),
            PAQUETS, GRIDS['energie_paquets'], 'en_'),
    chapter('energie_monstres', 56, 'mob_grinding_utils:saw', ('La ferme', 'Mob Farm'), ('Butin et expérience à la chaîne.', 'Loot and XP on a line.'),
            ELEVAGE, GRIDS['energie_monstres'], 'en_'),
    chapter('energie_ordis', 57, 'oc2r:computer', ('Les ordinateurs', 'Computers'), ('Programmer la machine.', 'Program the machine.'),
            ORDIS, GRIDS['energie_ordis'], 'en_'),
]
