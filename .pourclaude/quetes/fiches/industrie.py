from fiche import chapter, quest as q

# Acier, plomb et uranium : Almost Unified donne la priorité à Immersive Engineering, les quêtes visent donc ses objets.
SOURCES = [
    # minerais bruts extraits du sol
    'mekanism:raw_osmium', 'mekanism:raw_tin', 'immersiveengineering:raw_aluminum', 'immersiveengineering:raw_nickel',
    'immersiveengineering:raw_silver',
    # graines de chanvre : tombent des herbes
    'immersiveengineering:seed',
    # infuseur métallurgique : le contrôle prend l'ingrédient d'infusion (tag chimique) pour un tag d'objets
    'mekanism:alloy_infused', 'mekanism:alloy_reinforced', 'mekanism:alloy_atomic', 'mekanism:basic_control_circuit',
    'mekanism:enriched_iron', 'mekanism:ingot_bronze', 'mekanismgenerators:hohlraum',
    # chambre de réaction : même défaut avec l'eau (tag de fluide)
    'mekanism:substrate', 'mekanism:hdpe_pellet', 'immersiveengineering:dust_sulfur', 'mekanism:pellet_polonium',
    'mekanism:pellet_plutonium', 'mekanism:dust_refined_obsidian',
    # recettes dont le résultat est un tag (four à coke, four à alliages, fonderie) : le contrôle ne les voit pas
    'immersiveengineering:coal_coke', 'immersiveengineering:ingot_constantan', 'immersiveengineering:ingot_electrum',
    'immersiveengineering:ingot_uranium',
    # recettes d'établi avec un seau de fluide (créosote, acide de redstone, eau) : idem
    'immersiveengineering:treated_wood_horizontal', 'immersiveengineering:capacitor_lv', 'immersiveengineering:radiator',
    'immersiveengineering:capacitor_hv',
    # minerai ; graphite (résultat en tag du presseur) ; carotte tirée du sol par le carottier
    'mekanism:fluorite_gem', 'immersiveengineering:dust_hop_graphite', 'immersiveengineering:coresample',
    # sous-produits de la distillation et du coker, bouteille remplie à la machine d'embouteillage
    'immersivepetroleum:bitumen', 'immersivepetroleum:petcoke', 'immersivepetroleum:gasoline_bottle',
    'immersivepetroleum:asphalt',  # recette d'établi avec un seau d'eau
]


def full(name, ns):
    return name if ':' in name else f'{ns}:{name}'


def m(name, n=1):
    return ('item', full(name, 'mekanism'), n)


def g(name, n=1):
    return ('item', full(name, 'mekanismgenerators'), n)


def t(name, n=1):
    return ('item', full(name, 'mekanismtools'), n)


def ie(name, n=1):
    return ('item', full(name, 'immersiveengineering'), n)


def ip(name, n=1):
    return ('item', full(name, 'immersivepetroleum'), n)


def adv(name, mod='immersiveengineering'):
    return ('advancement', f'{mod}:{name}')


IE = 'immersiveengineering:'
IP = 'immersivepetroleum:'
MK = 'mekanism:'
MG = 'mekanismgenerators:'

# ---------------------------------------------------------------- Mekanism : fondations

MEK_DEBUTS = [
    q('ind_osmium', '', 'n', m('ingot_osmium', 16), ("L'osmium", 'Osmium'),
      ("Le métal de base de Mekanism : un minerai pâle, présent à presque toutes les hauteurs. Fonds-le en lingots. Les ingénieurs Skyzer en faisaient le cœur de toutes leurs machines.",
       "Mekanism's base metal: a pale ore found at almost any height. Smelt it into ingots. Skyzer engineers put it at the heart of every machine.")),
    q('ind_infuseur', 'ind_osmium', 'g', m('metallurgic_infuser'), ("L'infuseur", 'Metallurgic Infuser'),
      ("Fours, fer, redstone et un lingot d'osmium. Il **infuse** une matière (redstone, charbon, diamant...) dans un métal : presque tout Mekanism en sort.",
       "Furnaces, iron, redstone and an osmium ingot. It **infuses** a material (redstone, carbon, diamond...) into a metal: nearly all Mekanism comes from it.")),
    q('ind_fer_enrichi', 'ind_infuseur', 'p', m('enriched_iron', 8), ('Le fer enrichi', 'Enriched Iron'),
      ("Fer infusé de charbon : la première moitié de la recette de l'acier.",
       "Iron infused with carbon: the first half of the steel recipe.")),
    q('ind_acier', 'ind_fer_enrichi', 'n', ie('ingot_steel', 16), ("L'acier", 'Steel'),
      ("Infuse encore du charbon dans le fer enrichi, tu obtiens de la **poudre d'acier** à cuire. Ce lingot est le même que celui d'Immersive Engineering : les deux industries le partagent.",
       "Infuse more carbon into enriched iron to get **steel dust**, then smelt it. It is the very same ingot as Immersive Engineering's: both industries share it.")),
    q('ind_alliage', 'ind_infuseur', 'n', m('alloy_infused', 8), ("L'alliage infusé", 'Infused Alloy'),
      ("Fer et redstone dans l'infuseur. Il entre dans les circuits avancés, les tuyaux et les machines.",
       "Iron and redstone in the infuser. It goes into advanced circuits, pipes and machines.")),
    q('ind_circuit', 'ind_infuseur', 'n', m('basic_control_circuit', 8), ('Le circuit basique', 'Basic Circuit'),
      ("Un lingot d'osmium infusé de redstone. C'est le cerveau des premières machines : fais-en beaucoup.",
       "An osmium ingot infused with redstone. The brain of early machines: make plenty.")),
    q('ind_carter', 'ind_acier ind_circuit', 'g', m('steel_casing', 4), ("Le carter d'acier", 'Steel Casing'),
      ("Acier, verre et osmium : le châssis de toutes les machines à venir.",
       "Steel, glass and osmium: the frame of every machine ahead.")),
    q('ind_enrichissement', 'ind_carter', 'n', m('enrichment_chamber'), ("L'enrichissement", 'Enrichment Chamber'),
      ("La première machine qui **double tes minerais** : un bloc de minerai donne deux poudres, à cuire ensuite. Elle enrichit aussi le charbon et la redstone pour l'infuseur.",
       "The first machine that **doubles your ores**: one ore block gives two dusts to smelt. It also enriches carbon and redstone for the infuser.")),
    q('ind_broyeur', 'ind_carter', 'n', m('crusher'), ('Le broyeur', 'Crusher'),
      ("Il réduit lingots et végétaux en poudre. Avec des feuilles ou des plantes, il donne le **biocarburant**, précieux pour l'énergie et le plastique.",
       "It grinds ingots and plants to dust. Leaves and crops give **bio fuel**, precious for power and plastic.")),
    q('ind_fonderie', 'ind_carter', 'p', m('energized_smelter'), ('Le four électrique', 'Energized Smelter'),
      ("Un four qui avale de l'énergie au lieu du charbon, et qu'on peut améliorer.",
       "A furnace that eats power instead of coal, and accepts upgrades.")),
    q('ind_scierie', 'ind_carter', 'p', m('precision_sawmill'), ('La scierie', 'Precision Sawmill'),
      ("Elle tire plus de planches d'une bûche et produit de la **sciure**, utile pour le carton.",
       "It gets more planks from a log and yields **sawdust**, used for cardboard.")),
    q('ind_bronze', 'ind_alliage', 'p', m('ingot_bronze', 8), ('Le bronze', 'Bronze'),
      ("Du cuivre infusé d'étain. L'étain se fond comme l'osmium ; le bronze sert à des modules et à de l'équipement.",
       "Copper infused with tin. Tin smelts like osmium; bronze feeds modules and gear.")),
    q('ind_poudre_acier', 'ind_broyeur', 'p', m('dust_charcoal', 16), ('La poudre de bois', 'Charcoal Dust'),
      ("Le charbon de bois broyé nourrit l'infuseur et les réactions chimiques : une forêt remplace la mine.",
       "Crushed charcoal feeds the infuser and chemistry: a forest replaces the mine.")),
    q('ind_compresseur', 'ind_enrichissement', 'p', m('osmium_compressor'), ("Le compresseur", 'Osmium Compressor'),
      ("Il presse de l'osmium dans certaines poudres pour faire des lingots : c'est la voie de l'**obsidienne raffinée**.",
       "It presses osmium into some dusts to make ingots: the road to **refined obsidian**.")),
    q('ind_combineur', 'ind_circuit_elite ind_alliage_renforce', 'p', m('combiner'), ('Le combineur', 'Combiner'),
      ("Il rend un bloc de minerai à partir de minerai brut et de pierre. Il faut des alliages renforcés et des circuits d'élite.",
       "It rebuilds an ore block from raw ore and stone. Needs reinforced alloy and elite circuits.")),
    q('ind_alliage_renforce', 'ind_alliage', 'n', m('alloy_reinforced', 8), ('Alliage renforcé', 'Reinforced Alloy'),
      ("Infuse du **diamant** dans l'alliage infusé. Palier vers les circuits d'élite.",
       "Infuse **diamond** into infused alloy. A step toward elite circuits.")),
    q('ind_circuit_avance', 'ind_circuit ind_alliage', 'n', m('advanced_control_circuit', 4), ('Le circuit avancé', 'Advanced Circuit'),
      ("Un circuit basique et deux alliages infusés.", "A basic circuit and two infused alloys.")),
    q('ind_circuit_elite', 'ind_circuit_avance ind_alliage_renforce', 'n', m('elite_control_circuit', 4), ("Le circuit d'élite", 'Elite Circuit'),
      ("Circuit avancé et alliage renforcé : la porte des chaînes de traitement lourdes.",
       "Advanced circuit plus reinforced alloy: the gate to heavy processing.")),
]
MEK_DEBUTS_GRID = '''
osmium infuseur fer_enrichi acier carter enrichissement compresseur
. . . . . broyeur poudre_acier
. . alliage bronze . fonderie .
. . circuit . . scierie .
. . . circuit_avance . circuit_elite combineur
. . . alliage_renforce . . .
'''

# ---------------------------------------------------------------- Mekanism : énergie

MEK_ENERGIE = [
    q('ind_energie', 'ind_carter', 'p', ('check',), ("L'énergie", 'Power'),
      ("Sans courant, rien ne tourne. Il faut **produire**, **transporter** et **stocker** l'énergie. Commence par un générateur, puis des câbles.",
       "Without power nothing runs. You must **generate**, **carry** and **store** energy. Start with a generator, then cables."),
      icon=MK + 'basic_energy_cube'),
    q('ind_gen_chaleur', 'ind_energie', 'p', g('heat_generator'), ('Générateur thermique', 'Heat Generator'),
      ("Planches, fer, cuivre, osmium et un four. Pose de la **lave** contre ses côtés, ou nourris-le de combustible.",
       "Planks, iron, copper, osmium and a furnace. Put **lava** next to it or feed it fuel.")),
    q('ind_gen_bio', 'ind_energie ind_broyeur', 'p', g('bio_generator'), ('Le bio-générateur', 'Bio Generator'),
      ("Il brûle le biocarburant du broyeur : une ferme suffit à l'alimenter.",
       "It burns the crusher's bio fuel: a farm is enough to feed it.")),
    q('ind_cables', 'ind_energie', 'p', m('basic_universal_cable', 16), ('Les câbles', 'Universal Cables'),
      ("Acier et redstone. Les câbles relient générateurs, cubes et machines.",
       "Steel and redstone. Cables link generators, cubes and machines.")),
    q('ind_cube', 'ind_cables', 'n', m('basic_energy_cube'), ("Le cube d'énergie", 'Energy Cube'),
      ("La réserve de ton usine. Il se charge d'un côté et débite de l'autre (configure-le au **configurateur**).",
       "Your factory's buffer. It charges on one side and feeds from another (set it with the **configurator**).")),
    q('ind_tablette', 'ind_energie', 'p', m('energy_tablet', 4), ("La tablette d'énergie", 'Energy Tablet'),
      ("Or, redstone et alliage infusé. La pile qui entre dans les cubes, les panneaux et les outils.",
       "Gold, redstone and infused alloy. The cell used in cubes, panels and tools.")),
    q('ind_configurateur', 'ind_tablette', 'p', m('configurator'), ('Le configurateur', 'Configurator'),
      ("L'outil clé de Mekanism : il règle les faces des machines et des tuyaux.",
       "Mekanism's key tool: it sets the faces of machines and pipes.")),
    q('ind_solaire', 'ind_tablette ind_gen_chaleur', 'p', [g('solar_panel', 3), g('solar_generator')], ('Le solaire', 'Solar Power'),
      ("Trois panneaux et une tablette font un générateur solaire. Gratuit, mais seulement de jour, sous le ciel dégagé.",
       "Three panels and a tablet make a solar generator. Free, but daytime only, under open sky.")),
    q('ind_eolienne', 'ind_tablette', 'p', g('wind_generator'), ("L'éolienne", 'Wind Generator'),
      ("Plus elle est haute, plus elle produit. Plante-la au sommet d'une montagne.",
       "The higher it stands, the more it makes. Plant it on a mountaintop.")),
    q('ind_solaire_avance', 'ind_solaire', 'p', g('advanced_solar_generator'), ('Solaire avancé', 'Advanced Solar'),
      ("Quatre générateurs solaires réunis, pour bien plus de courant.",
       "Four solar generators combined for far more power.")),
    q('ind_cube_avance', 'ind_cube ind_alliage', 'p', m('advanced_energy_cube'), ('Le cube avancé', 'Advanced Cube'),
      ("Plus de capacité et de débit.", "More capacity and throughput.")),
    q('ind_cube_elite', 'ind_cube_avance ind_alliage_renforce', 'p', m('elite_energy_cube'), ("Le cube d'élite", 'Elite Cube'),
      ("De quoi absorber les pics de consommation d'une grosse usine.",
       "Enough to soak the spikes of a big factory.")),
    q('ind_cube_ultime', 'ind_cube_elite', 'p', m('ultimate_energy_cube'), ('Le cube ultime', 'Ultimate Cube'),
      ("Alliages **atomiques** et diamants : la plus grande réserve en un seul bloc.",
       "**Atomic** alloys and diamonds: the largest single-block store.")),
    q('ind_chargeur', 'ind_cube', 'p', m('chargepad'), ('La dalle de charge', 'Chargepad'),
      ("Pose-toi dessus pour recharger les objets à énergie, de n'importe quel mod.",
       "Stand on it to recharge energy items from any mod.")),
    q('ind_gaz', 'ind_solaire ind_gen_bio ind_electrolyse', 'n', g('gas_burning_generator'), ('Générateur à gaz', 'Gas Generator'),
      ("Il brûle l'**hydrogène** de l'électrolyseur, et surtout l'**éthylène**, bien plus puissant.",
       "It burns the separator's **hydrogen**, and above all **ethene**, far stronger.")),
]
MEK_ENERGIE_GRID = '''
. gen_chaleur . solaire solaire_avance .
. gen_bio . . gaz .
energie tablette configurateur . . .
. . eolienne . . .
. cables cube chargeur . .
. . . cube_avance cube_elite cube_ultime
'''

# ---------------------------------------------------------------- Mekanism : traitement des minerais

MEK_MINERAIS = [
    q('ind_minerais', 'ind_enrichissement', 'p', ('check',), ('Multiplier le minerai', 'Ore Multiplying'),
      ("Quatre paliers : **x2** (enrichissement), **x3** (purification), **x4** (injection), **x5** (dissolution). Chaque palier s'ajoute devant la chaîne précédente, sans la jeter.",
       "Four tiers: **x2** (enrichment), **x3** (purification), **x4** (injection), **x5** (dissolution). Each tier is added in front of the previous chain."),
      icon=MK + 'enrichment_chamber'),
    q('ind_poudres', 'ind_minerais', 'p', m('dust_osmium', 16), ('Les poudres', 'Dusts'),
      ("Passe du minerai dans l'enrichissement, puis les poudres au four : tu as déjà doublé le rendement.",
       "Run ore through the enrichment chamber, then smelt the dust: yield doubled already.")),
    q('ind_electrolyse', 'ind_minerais', 'g', m('electrolytic_separator'), ("L'électrolyseur", 'Electrolytic Separator'),
      ("Il sépare l'eau en **hydrogène** et **oxygène**, la saumure en chlore et sodium. Premier maillon de toute la chimie.",
       "It splits water into **hydrogen** and **oxygen**, brine into chlorine and sodium. First link of all chemistry.")),
    q('ind_coeur_electro', 'ind_minerais', 'p', m('electrolytic_core'), ('Le cœur électrolytique', 'Electrolytic Core'),
      ("Poudres de fer, d'or et d'osmium autour d'alliage : la pièce maîtresse de l'électrolyseur et du générateur à gaz.",
       "Iron, gold and osmium dusts around alloy: the key part of the separator and gas generator.")),
    q('ind_tubes', 'ind_electrolyse', 'p', m('basic_pressurized_tube', 16), ('Les tubes à gaz', 'Pressurized Tubes'),
      ("Acier et verre : ils transportent les gaz entre les machines.", "Steel and glass: they carry gases between machines.")),
    q('ind_purification', 'ind_electrolyse ind_circuit_avance', 'n', m('purification_chamber'), ('La purification', 'Purification'),
      ("Avec de l'**oxygène**, un minerai brut donne deux **mottes**, soit trois depuis un bloc de minerai : le palier x3.",
       "With **oxygen**, ore yields **clumps**, three per ore block: the x3 tier.")),
    q('ind_mottes', 'ind_purification ind_broyeur', 'p', m('clump_iron', 8), ('Les mottes', 'Clumps'),
      ("Les mottes vont au broyeur (poudre sale), puis à l'enrichissement, puis au four. La chaîne s'allonge : automatise-la.",
       "Clumps go to the crusher (dirty dust), then enrichment, then the furnace. The chain grows: automate it.")),
    q('ind_infuseur_chimique', 'ind_electrolyse ind_circuit', 'n', m('chemical_infuser'), ('Infuseur chimique', 'Chemical Infuser'),
      ("Il marie deux gaz. Hydrogène et chlore font le **chlorure d'hydrogène**.",
       "It blends two gases. Hydrogen and chlorine make **hydrogen chloride**.")),
    q('ind_injection', 'ind_purification ind_infuseur_chimique ind_circuit_elite', 'n', m('chemical_injection_chamber'), ("L'injection", 'Injection Chamber'),
      ("Au chlorure d'hydrogène, le minerai devient des **éclats** : le palier x4. Les éclats rejoignent la purification.",
       "With hydrogen chloride, ore becomes **shards**: the x4 tier. Shards then feed purification.")),
    q('ind_eclats_minerai', 'ind_injection', 'p', m('shard_gold', 8), ('Les éclats de métal', 'Metal Shards'),
      ("Injecte de l'or brut : les éclats repassent ensuite par les mottes et les poudres.",
       "Inject raw gold: shards then run through clumps and dusts.")),
    q('ind_oxydeur', 'ind_infuseur_chimique', 'p', m('chemical_oxidizer'), ("L'oxydeur", 'Chemical Oxidizer'),
      ("Il transforme une matière solide en gaz : soufre, sel, lithium, uranium.",
       "It turns solids into gas: sulfur, salt, lithium, uranium.")),
    q('ind_soufre', 'ind_oxydeur', 'p', ie('dust_sulfur', 8), ('Le soufre', 'Sulfur'),
      ("La chambre de réaction en tire du charbon, Immersive Engineering l'extrait aussi. Oxydé puis infusé d'oxygène et de vapeur d'eau, il devient l'**acide sulfurique**.",
       "The reaction chamber draws it from coal, Immersive Engineering too. Oxidised, then blended with oxygen and water vapour, it becomes **sulfuric acid**.")),
    q('ind_fluorite', 'ind_minerais', 'p', m('fluorite_gem', 16), ('La fluorite', 'Fluorite'),
      ("Un minerai des profondeurs. Avec l'acide sulfurique, elle donne l'acide fluorhydrique, vital pour l'uranium.",
       "A deep ore. With sulfuric acid it gives hydrofluoric acid, vital for uranium.")),
    q('ind_circuit_ultime', 'ind_circuit_elite', 'n', m('ultimate_control_circuit', 4), ('Le circuit ultime', 'Ultimate Circuit'),
      ("Circuit d'élite et alliages **atomiques** (obsidienne enrichie infusée dans l'alliage renforcé). Il ouvre le x5 et le nucléaire.",
       "Elite circuit plus **atomic** alloys (enriched obsidian infused into reinforced alloy). It opens x5 and nuclear.")),
    q('ind_dissolution', 'ind_circuit_ultime ind_oxydeur ind_fluorite ind_injection', 'f', m('chemical_dissolution_chamber'), ('La dissolution', 'Dissolution Chamber'),
      ("L'acide sulfurique dissout le minerai en **boue sale**. Le sommet du traitement : le palier x5.",
       "Sulfuric acid dissolves ore into **dirty slurry**. The peak of processing: the x5 tier.")),
    q('ind_laveur', 'ind_dissolution', 'p', m('chemical_washer'), ('Le laveur', 'Chemical Washer'),
      ("Il rince la boue sale avec de l'eau pour en faire de la boue propre.", "It rinses dirty slurry with water into clean slurry.")),
    q('ind_cristalliseur', 'ind_laveur', 'n', [m('chemical_crystallizer'), m('crystal_iron', 16)], ('Le cristalliseur', 'Crystallizer'),
      ("La boue propre devient des **cristaux**, qui repartent vers l'injection. Seize cristaux prouvent que la chaîne x5 tourne de bout en bout.",
       "Clean slurry becomes **crystals**, which go back to injection. Sixteen crystals prove the whole x5 chain runs.")),
]
MEK_MINERAIS_GRID = '''
minerais poudres . . . . .
. coeur_electro tubes . . . .
. electrolyse purification mottes . . .
. . infuseur_chimique injection eclats_minerai . .
. fluorite . oxydeur soufre . .
. . circuit_ultime . dissolution laveur cristalliseur
'''

# ---------------------------------------------------------------- Mekanism : chimie, fluides, plastique

MEK_CHIMIE = [
    q('ind_chimie', 'ind_electrolyse', 'p', ('check',), ('La chimie', 'Chemistry'),
      ("Gaz, liquides, saumure et plastique : la partie que les Comptoirs appellent la « Sève noire ».",
       "Gases, liquids, brine and plastic: what the Trading Posts call the 'black sap'."), icon=MK + 'hdpe_sheet'),
    q('ind_tuyaux', 'ind_chimie', 'p', m('basic_mechanical_pipe', 16), ('Tuyaux à fluides', 'Mechanical Pipes'),
      ("Acier et seau. Ils transportent les liquides.", "Steel and a bucket. They carry fluids.")),
    q('ind_cuve_fluide', 'ind_tuyaux', 'p', m('basic_fluid_tank'), ('La cuve à fluide', 'Fluid Tank'),
      ("Une réserve portable qui sert aussi de seau.", "A portable store that doubles as a bucket.")),
    q('ind_pompe', 'ind_tuyaux', 'n', m('electric_pump'), ('La pompe électrique', 'Electric Pump'),
      ("Elle pompe n'importe quel liquide. Une **amélioration de filtre** lui fait extraire de l'**eau lourde** de l'eau.",
       "It pumps any fluid. A **filter upgrade** makes it draw **heavy water** from water.")),
    q('ind_cuve_gaz', 'ind_chimie', 'p', m('basic_chemical_tank'), ('La cuve chimique', 'Chemical Tank'),
      ("Elle stocke gaz, boues et pigments.", "It stores gases, slurries and pigments.")),
    q('ind_condensateur', 'ind_cuve_gaz ind_cuve_fluide', 'p', m('rotary_condensentrator'), ('Le condensateur', 'Condensentrator'),
      ("Il transforme un gaz en liquide, et l'inverse : c'est lui qui fait la **vapeur d'eau**.",
       "Turns gas into liquid and back: it makes **water vapour**.")),
    q('ind_reacteur_pression', 'ind_chimie ind_enrichissement', 'n', m('pressurized_reaction_chamber'), ('Chambre de réaction', 'Reaction Chamber'),
      ("Un solide, un liquide, un gaz : il en sort autre chose. Soufre, substrat et plastique naissent ici.",
       "A solid, a liquid, a gas: something new comes out. Sulfur, substrate and plastic are born here.")),
    q('ind_biocarburant', 'ind_chimie ind_broyeur', 'p', m('bio_fuel', 32), ('Le biocarburant', 'Bio Fuel'),
      ("Broie feuilles, cultures et plantes. La base du plastique.", "Grind leaves, crops and plants. The base of plastic.")),
    q('ind_substrat', 'ind_biocarburant ind_reacteur_pression', 'n', m('substrate', 16), ('Le substrat', 'Substrate'),
      ("Biocarburant, eau et hydrogène dans la chambre de réaction : du **substrat** et de l'**éthylène**. Substrat, eau et éthylène font ensuite plus de substrat.",
       "Bio fuel, water and hydrogen in the reaction chamber: **substrate** and **ethene**. Substrate, water and ethene then make more substrate.")),
    q('ind_pastilles', 'ind_substrat', 'n', m('hdpe_pellet', 32), ('Pastilles de PEHD', 'HDPE Pellets'),
      ("Substrat, éthylène liquide et oxygène : le plastique.", "Substrate, liquid ethene and oxygen: plastic.")),
    q('ind_feuilles', 'ind_pastilles', 'n', m('hdpe_sheet', 16), ('Les feuilles de PEHD', 'HDPE Sheets'),
      ("Enrichis les pastilles. Les feuilles équipent la station de modification et toute la MekaSuit.",
       "Enrich the pellets. Sheets equip the modification station and the whole MekaSuit.")),
    q('ind_bloc_evap', 'ind_chimie ind_circuit_avance', 'p', [m('thermal_evaporation_block', 16), m('thermal_evaporation_controller')], ("L'évaporation", 'Evaporation Plant'),
      ("Une tour à ciel ouvert, chauffée par le soleil, avec un contrôleur et des vannes. L'eau y devient **saumure**.",
       "An open-topped tower warmed by the sun, with a controller and valves. Water becomes **brine** inside.")),
    q('ind_vannes', 'ind_bloc_evap', 'p', m('thermal_evaporation_valve', 2), ("Les vannes d'évaporation", 'Evaporation Valves'),
      ("Une pour faire entrer l'eau, une pour sortir la saumure.", "One to bring water in, one to draw brine out.")),
    q('ind_lithium', 'ind_vannes ind_condensateur', 'p', m('dust_lithium', 8), ('Le lithium', 'Lithium'),
      ("Fais évaporer la saumure à son tour : elle donne du lithium, que le condensateur passe à l'état gazeux avant la cristallisation.",
       "Evaporate brine again to get lithium, which the condensentrator turns to gas before crystallising.")),
    q('ind_sel', 'ind_vannes', 'p', m('salt', 16), ('Le sel', 'Salt'),
      ("Cristallise la saumure. Le sel, oxydé, redevient saumure.", "Crystallise brine. Oxidised, salt turns back into brine.")),
    q('ind_citerne', 'ind_cuve_fluide ind_circuit', 'p', [m('dynamic_tank', 16), m('dynamic_valve', 2)], ('La citerne dynamique', 'Dynamic Tank'),
      ("Une cuve multibloc géante pour les fluides et les gaz. Sa taille est libre.", "A giant multiblock store for fluids and gases, of any size.")),
]
MEK_CHIMIE_GRID = '''
. tuyaux cuve_fluide citerne . . .
. . pompe . . . .
. cuve_gaz . condensateur lithium . .
chimie bloc_evap vannes sel . . .
. biocarburant . substrat pastilles feuilles .
. reacteur_pression . . . . .
'''

# ---------------------------------------------------------------- Mekanism : logistique

MEK_LOGISTIQUE = [
    q('ind_logistique', 'ind_carter', 'p', ('check',), ('La logistique', 'Logistics'),
      ("Une usine qui tourne seule : transporter, trier, stocker, accélérer.", "A factory that runs itself: move, sort, store, speed up."),
      icon=MK + 'basic_logistical_transporter'),
    q('ind_transporteurs', 'ind_logistique', 'n', m('basic_logistical_transporter', 16), ('Les transporteurs', 'Transporters'),
      ("Des tubes à objets : configure les sorties des machines et tout circule.", "Item pipes: set machine outputs and everything flows.")),
    q('ind_bacs', 'ind_logistique', 'p', m('basic_bin', 2), ('Les bacs', 'Bins'),
      ("Un très grand stock d'un seul objet, idéal pour les poudres.", "A large stock of a single item, ideal for dusts.")),
    q('ind_trieur', 'ind_transporteurs', 'p', m('logistical_sorter'), ('Le trieur', 'Logistical Sorter'),
      ("Des filtres décident quoi sort du coffre et dans quel couloir.", "Filters decide what leaves the chest and down which lane.")),
    q('ind_restrictif', 'ind_transporteurs', 'p', [m('restrictive_transporter', 4), m('diversion_transporter', 2)], ('Routes et détours', 'Routes and Detours'),
      ("Le restrictif n'est pris qu'en dernier recours ; le détour obéit à la redstone.", "The restrictive one is a last resort; the diversion obeys redstone.")),
    q('ind_transport_avance', 'ind_transporteurs ind_alliage', 'p', m('advanced_logistical_transporter', 8), ('Transport rapide', 'Faster Transport'),
      ("Huit basiques et un alliage : le flux accélère.", "Eight basic ones plus an alloy: flow speeds up.")),
    q('ind_vitesse', 'ind_logistique ind_alliage', 'n', m('upgrade_speed', 4), ('Amélioration vitesse', 'Speed Upgrade'),
      ("Insérée dans une machine, elle l'accélère au prix d'une consommation plus forte.", "Slot it into a machine: faster, but hungrier.")),
    q('ind_energie_amelio', 'ind_vitesse', 'p', m('upgrade_energy', 4), ('Amélioration énergie', 'Energy Upgrade'),
      ("Elle compense la soif des améliorations de vitesse.", "It offsets the appetite of speed upgrades.")),
    q('ind_filtre_amelio', 'ind_vitesse', 'p', [m('upgrade_filter'), m('upgrade_muffling')], ('Filtre et silence', 'Filter and Muffling'),
      ("Le filtre sert à l'eau lourde, le silence à la paix de ton atelier.", "Filter for heavy water, muffling for your peace of mind.")),
    q('ind_installeur', 'ind_circuit ind_logistique', 'p', m('basic_tier_installer', 2), ("L'installeur de palier", 'Tier Installer'),
      ("Clic droit sur une machine : elle devient une **usine** qui traite plusieurs objets à la fois.",
       "Right-click a machine: it becomes a **factory** that handles several items at once.")),
    q('ind_usines', 'ind_installeur ind_enrichissement', 'n', m('basic_enriching_factory'), ("L'usine", 'Factory'),
      ("Trois enrichissements en un bloc. Les paliers suivants en font cinq, sept puis neuf.",
       "Three enrichment chambers in one block. Higher tiers make it five, seven, then nine.")),
    q('ind_installeur_sup', 'ind_usines ind_circuit_avance', 'p', m('advanced_tier_installer', 2), ('Usines avancées', 'Advanced Factories'),
      ("Le palier suivant : cinq opérations en parallèle.", "Next tier: five operations in parallel.")),
    q('ind_assembleur', 'ind_logistique ind_circuit', 'p', [m('formulaic_assemblicator'), m('crafting_formula', 4)], ("L'assembleur", 'Assemblicator'),
      ("Il fabrique en boucle à partir d'une **formule** enregistrée.", "It crafts on repeat from a stored **formula**.")),
    q('ind_cartes', 'ind_transporteurs', 'p', m('configuration_card'), ('La carte de réglage', 'Configuration Card'),
      ("Copie les réglages d'une machine et colle-les sur les suivantes.", "Copy a machine's settings and paste them onto others.")),
    q('ind_teleporteur_coeur', 'ind_alliage_renforce ind_logistique', 'n', m('teleportation_core'), ('Noyau de téléport.', 'Teleportation Core'),
      ("Alliages **atomiques**, lapis, or et diamant. Le cœur des technologies de déplacement des Skyzer.",
       "**Atomic** alloy, lapis, gold and diamond. The heart of Skyzer travel tech.")),
    q('ind_teleporteur', 'ind_teleporteur_coeur', 'n', [m('teleporter'), m('teleporter_frame', 9)], ('Le téléporteur', 'Teleporter'),
      ("Un cadre, un téléporteur et de l'énergie : deux bases reliées instantanément.", "Frame, teleporter and power: two bases joined instantly.")),
    q('ind_teleporteur_poche', 'ind_teleporteur_coeur', 'p', m('portable_teleporter'), ('Téléport portable', 'Portable Teleporter'),
      ("Rentre à la base depuis n'importe où, tant qu'il est chargé.", "Head home from anywhere, as long as it is charged.")),
    q('ind_entangleur', 'ind_teleporteur ind_circuit_ultime', 'p', m('quantum_entangloporter'), ("L'entangleur", 'Entangloporter'),
      ("Il envoie objets, fluides, gaz et énergie à très grande distance, même d'une dimension à l'autre.",
       "It sends items, fluids, gas and power over vast distances, even across dimensions.")),
    q('ind_mineur', 'ind_teleporteur_coeur ind_trieur', 'f', m('digital_miner'), ('Le mineur numérique', 'Digital Miner'),
      ("Une carrière par filtres sur un rayon de 32 blocs, qui extrait sans défigurer le paysage.",
       "A filter-driven quarry within a 32 block radius that mines without scarring the land.")),
]
MEK_LOGISTIQUE_GRID = '''
. installeur usines installeur_sup
. assembleur . .
. vitesse energie_amelio .
logistique . filtre_amelio .
. bacs . cartes
. transporteurs transport_avance .
. . restrictif .
. . trieur mineur
. teleporteur_coeur teleporteur .
. . teleporteur_poche entangleur
'''

# ---------------------------------------------------------------- Mekanism : équipement

MEK_EQUIPEMENT = [
    q('ind_equipement', 'ind_alliage ind_circuit', 'p', ('check',), ("L'équipement", 'Equipment'),
      ("Ce que tu portes sur toi : outils, réservoirs, jetpack et, tout au bout, la MekaSuit.",
       "What you carry: tools, tanks, a jetpack and, at the very end, the MekaSuit."), icon=MK + 'jetpack'),
    q('ind_paxel', 'ind_equipement ind_osmium', 'p', t('osmium_paxel'), ('Le paxel', 'Paxel'),
      ("Pioche, hache et pelle en un seul outil. Fabrique d'abord les trois outils, puis réunis-les.",
       "Pickaxe, axe and shovel in one tool. Craft the three tools, then combine them.")),
    q('ind_paxel_acier', 'ind_paxel ind_acier', 'p', t('steel_paxel'), ("Le paxel d'acier", 'Steel Paxel'),
      ("Plus dur, plus durable.", "Harder and longer lasting.")),
    q('ind_obsidienne', 'ind_equipement ind_compresseur', 'n', m('ingot_refined_obsidian', 8), ('Obsidienne raffinée', 'Refined Obsidian'),
      ("Enrichis l'obsidienne en poudre, infuse-la de diamant, puis passe-la au compresseur à osmium.",
       "Enrich obsidian to dust, infuse it with diamond, then run it through the osmium compressor.")),
    q('ind_armure_obsi', 'ind_obsidienne', 'n', t('refined_obsidian_chestplate'), ("Plastron d'obsidienne", 'Obsidian Chestplate'),
      ("La gamme d'obsidienne raffinée dépasse la netherite en protection. Fais tout l'ensemble.",
       "The refined obsidian set outclasses netherite in protection. Make the whole set.")),
    q('ind_scaphandre', 'ind_equipement ind_cuve_gaz', 'p', [m('scuba_mask'), m('scuba_tank')], ('Le scaphandre', 'Scuba Gear'),
      ("Remplis le réservoir d'oxygène et respire sous l'eau ou dans le vide.", "Fill the tank with oxygen and breathe underwater or in the void.")),
    q('ind_jetpack', 'ind_equipement ind_cuve_gaz', 'n', m('jetpack'), ('Le jetpack', 'Jetpack'),
      ("Rempli d'**hydrogène** de l'électrolyseur, il te fait voler.", "Filled with **hydrogen** from the separator, it lets you fly.")),
    q('ind_bottes', 'ind_equipement ind_tablette', 'p', m('free_runners'), ('Les free runners', 'Free Runners'),
      ("Elles absorbent les chutes et franchissent les marches d'un bloc.", "They absorb falls and step up full blocks.")),
    q('ind_disassembleur', 'ind_obsidienne ind_tablette', 'p', m('atomic_disassembler'), ('Désassembleur atomique', 'Atomic Disassembler'),
      ("Un outil à énergie polyvalent qui creuse vite et frappe fort.", "A powered multi-tool that digs fast and hits hard.")),
    q('ind_radio', 'ind_equipement', 'p', [m('geiger_counter'), m('dosimeter')], ('Mesurer le danger', 'Measuring Danger'),
      ("Le compteur Geiger mesure la radiation ambiante, le dosimètre celle que tu as prise.",
       "The Geiger counter reads ambient radiation, the dosimeter your own dose.")),
    q('ind_combinaison', 'ind_radio', 'p', [m('hazmat_mask'), m('hazmat_gown'), m('hazmat_pants'), m('hazmat_boots')], ('La combinaison', 'Hazmat Suit'),
      ("Plomb et teinture orange. **Obligatoire** avant de toucher au nucléaire.", "Lead and orange dye. **Mandatory** before touching nuclear.")),
    q('ind_module_base', 'ind_feuilles ind_bronze ind_equipement', 'p', m('module_base', 4), ('La base de module', 'Module Base'),
      ("PEHD, étain et bronze : le socle de tous les modules.", "HDPE, tin and bronze: the base of every module.")),
    q('ind_station', 'ind_module_base ind_circuit_ultime', 'n', m('modification_station'), ('Station de modif.', 'Modification Station'),
      ("Elle installe les modules sur la MekaSuit et le Meka-Tool.", "It installs modules on the MekaSuit and Meka-Tool.")),
    q('ind_polonium_usage', 'ind_polonium', 'p', m('pellet_polonium', 4), ('Des billes rares', 'Rare Pellets'),
      ("Le polonium vient des déchets d'un réacteur à fission. La MekaSuit en réclame.",
       "Polonium comes from fission reactor waste. The MekaSuit demands it.")),
    q('ind_mekatool', 'ind_station ind_polonium_usage ind_disassembleur', 'n', m('meka_tool'), ('Le Meka-Tool', 'Meka-Tool'),
      ("L'outil ultime, à modules.", "The ultimate modular tool.")),
    q('ind_mekasuit', 'ind_station ind_polonium_usage', 'f', [m('mekasuit_helmet'), m('mekasuit_bodyarmor'), m('mekasuit_pants'), m('mekasuit_boots')], ('La MekaSuit', 'MekaSuit'),
      ("Netherite, PEHD, polonium et cellules d'induction : l'armure la plus avancée de l'industrie.",
       "Netherite, HDPE, polonium and induction cells: industry's most advanced armour.")),
    q('ind_module_vol', 'ind_mekasuit ind_jetpack', 'p', m('module_jetpack_unit'), ('Le module jetpack', 'Jetpack Unit'),
      ("Le jetpack intégré à la cuirasse.", "The jetpack built into the chestplate.")),
]
MEK_EQUIPEMENT_GRID = '''
. paxel paxel_acier . . .
. obsidienne armure_obsi . . .
. . disassembleur . . .
. scaphandre . . mekatool .
equipement jetpack . polonium_usage . .
. bottes . . mekasuit .
. radio combinaison . . module_vol
. module_base station . . .
'''

# ---------------------------------------------------------------- Mekanism : nucléaire et fin de jeu

MEK_NUCLEAIRE = [
    q('ind_nucleaire', 'ind_circuit_ultime', 'p', ('check',), ('Le feu des Étoiles', 'Fire of the Stars'),
      ("La **fission** puis la **fusion** : une énergie colossale et une radiation qui ne pardonne pas. Combinaison d'abord.",
       "**Fission** then **fusion**: colossal power and unforgiving radiation. Suit up first."), icon=MK + 'pellet_plutonium'),
    q('ind_uranium', 'ind_nucleaire', 'p', ie('ingot_uranium', 16), ("L'uranium", 'Uranium'),
      ("Le minerai se fond en lingots, inoffensifs sous cette forme.", "Smelt the ore into ingots, harmless in this form.")),
    q('ind_yellowcake', 'ind_uranium', 'p', m('yellow_cake_uranium', 16), ('Le yellow cake', 'Yellow Cake'),
      ("Enrichis les lingots. Puis **oxyde**, mêle à l'acide fluorhydrique et **centrifuge** : tu obtiens le combustible fissile.",
       "Enrich the ingots. Then **oxidise**, blend with hydrofluoric acid and **centrifuge** into fissile fuel.")),
    q('ind_centrifugeuse', 'ind_nucleaire', 'n', m('isotopic_centrifuge'), ('La centrifugeuse', 'Centrifuge'),
      ("Elle sépare les isotopes : combustible et, plus tard, plutonium.", "It separates isotopes: fuel and, later, plutonium.")),
    q('ind_coque_fission', 'ind_yellowcake ind_centrifugeuse', 'n', [g('fission_reactor_casing', 32), g('fission_reactor_port', 4)], ('La cuve de fission', 'Fission Casing'),
      ("Acier plombé. Les ports font entrer le combustible et l'eau et sortir vapeur et déchets.",
       "Lead-lined steel. Ports bring in fuel and water and let out steam and waste.")),
    q('ind_barres', 'ind_coque_fission', 'n', [g('fission_fuel_assembly', 4), g('control_rod_assembly', 2)], ('Crayons et barres', 'Fuel and Control'),
      ("Des piles d'**assemblages de combustible** coiffées d'une **barre de contrôle**. Commence à faible débit et surveille la température.",
       "Stacks of **fuel assemblies** topped by a **control rod**. Start with a low burn rate and watch the heat.")),
    q('ind_turbine', 'ind_barres', 'n', [g('turbine_casing', 24), g('turbine_rotor', 3), g('turbine_blade', 6)], ('La turbine', 'Industrial Turbine'),
      ("La vapeur du réacteur y fait tourner des pales : c'est là que l'électricité sort.", "Reactor steam spins blades here: this is where the power comes out.")),
    q('ind_turbine_haut', 'ind_turbine', 'p', [g('rotational_complex'), g('electromagnetic_coil', 2), m('pressure_disperser', 8), g('turbine_vent', 4)], ('Haut de la turbine', 'Turbine Top'),
      ("Disperseurs, complexe rotatif, bobines et évents complètent la turbine. Les condenseurs recyclent l'eau.",
       "Dispersers, rotational complex, coils and vents finish the turbine. Condensers recycle water.")),
    q('ind_dechets', 'ind_barres', 'p', m('radioactive_waste_barrel', 2), ('Les déchets', 'Nuclear Waste'),
      ("Ne laisse jamais les déchets s'accumuler, et ne casse **jamais** un baril plein.", "Never let waste pile up, and **never** break a full barrel.")),
    q('ind_induction', 'ind_cube_elite ind_lithium ind_nucleaire', 'n', [m('induction_casing', 24), m('induction_port', 2), m('basic_induction_cell'), m('basic_induction_provider')], ("La matrice d'induction", 'Induction Matrix'),
      ("La batterie géante : un multibloc de cellules (capacité) et de fournisseurs (débit). Indispensable à côté d'un réacteur.",
       "The giant battery: cells for capacity, providers for throughput. A must beside a reactor.")),
]
MEK_NUCLEAIRE_GRID = '''
nucleaire uranium yellowcake coque_fission barres turbine turbine_haut
. centrifugeuse . . . dechets .
. induction . . . . .
'''

# ---------------------------------------------------------------- Mekanism : antimatière et fusion

MEK_ETOILES = [
    q('ind_etoiles', 'ind_dechets', 'p', ('check',), ('Après la fission', 'Beyond Fission'),
      ("Les déchets du réacteur sont une ressource : **polonium** et **plutonium** mènent à l'antimatière, et la fusion attend au bout.",
       "Reactor waste is a resource: **polonium** and **plutonium** lead to antimatter, and fusion waits at the end."), icon=MK + 'pellet_polonium'),
    q('ind_activateur', 'ind_etoiles', 'n', m('solar_neutron_activator'), ('Activateur solaire', 'Neutron Activator'),
      ("Le soleil change les déchets en **polonium**, et le lithium gazeux en **tritium**.", "Sunlight turns waste into **polonium**, and lithium gas into **tritium**.")),
    q('ind_polonium', 'ind_activateur ind_reacteur_pression', 'n', m('pellet_polonium', 8), ('Billes de polonium', 'Polonium Pellets'),
      ("Polonium, eau et fluorite dans la chambre de réaction.", "Polonium, water and fluorite in the reaction chamber.")),
    q('ind_plutonium', 'ind_etoiles ind_centrifugeuse', 'p', m('pellet_plutonium', 4), ('Billes de plutonium', 'Plutonium Pellets'),
      ("Centrifuge les déchets, puis passe le plutonium dans la chambre de réaction.", "Centrifuge waste, then run plutonium through the reaction chamber.")),
    q('ind_sps', 'ind_polonium ind_plutonium ind_feuilles', 'n', [m('sps_casing', 16), m('sps_port', 2), m('supercharged_coil')], ("Le SPS", 'Phase Shifter'),
      ("Le **Supercritical Phase Shifter** avale du polonium et une énergie folle pour en faire de l'antimatière.",
       "The **Supercritical Phase Shifter** eats polonium and absurd power to make antimatter.")),
    q('ind_antimatiere', 'ind_sps', 'n', m('pellet_antimatter'), ("L'antimatière", 'Antimatter'),
      ("La matière la plus rare de l'industrie. Elle ouvre le nucléosynthétiseur et les derniers modules.",
       "The rarest substance in industry. It opens the nucleosynthesizer and the last modules.")),
    q('ind_nucleosynth', 'ind_antimatiere', 'p', m('antiprotonic_nucleosynthesizer'), ('Le nucléosynthétiseur', 'Nucleosynthesizer'),
      ("Avec de l'antimatière, il transmute : charbon en diamant, crâne en crâne de wither.", "With antimatter it transmutes: coal to diamond, a skull into a wither skull.")),
    q('ind_cadre_fusion', 'ind_polonium ind_turbine', 'n', [g('fusion_reactor_frame', 16), g('fusion_reactor_controller'), g('fusion_reactor_port', 2)], ('Réacteur à fusion', 'Fusion Reactor'),
      ("Cadres au polonium, alliages atomiques et un contrôleur : la structure de la fusion.", "Polonium frames, atomic alloys and a controller: the fusion structure."),),
    q('ind_fusion_allumage', 'ind_cadre_fusion ind_deuterium ind_tritium', 'f', [g('hohlraum'), m('laser', 2), g('laser_focus_matrix')], ("L'allumage", 'Ignition'),
      ("Deutérium (eau lourde) et tritium forment le combustible. Remplis un **hohlraum**, place-le, puis frappe la matrice avec des **lasers** chargés.",
       "Deuterium (heavy water) and tritium make the fuel. Fill a **hohlraum**, insert it, then hit the focus matrix with charged **lasers**.")),
    q('ind_fragments', 'ind_plutonium', 'p', m('reprocessed_fissile_fragment', 8), ('Le retraitement', 'Reprocessing'),
      ("Injecte du chlorure d'hydrogène dans une bille de plutonium : tu récupères des fragments à réutiliser comme combustible.",
       "Inject hydrogen chloride into a plutonium pellet to recover fragments you can reuse as fuel.")),
    q('ind_deuterium', 'ind_etoiles ind_pompe ind_electrolyse', 'n', ('check',), ('Le deutérium', 'Deuterium'),
      ("La pompe électrique avec **amélioration de filtre** tire de l'eau lourde ; l'électrolyseur en fait du deutérium.",
       "The electric pump with a **filter upgrade** draws heavy water; the separator turns it into deuterium."), icon=MK + 'upgrade_filter'),
    q('ind_tritium', 'ind_activateur ind_lithium', 'n', ('check',), ('Le tritium', 'Tritium'),
      ("Envoie du lithium gazeux dans l'activateur à neutrons solaires : il en sort du tritium.",
       "Feed lithium gas into the solar neutron activator: tritium comes out."), icon=MK + 'solar_neutron_activator'),
]
MEK_ETOILES_GRID = '''
etoiles activateur polonium sps antimatiere nucleosynth
. . plutonium cadre_fusion . .
. . tritium fragments . .
. deuterium . . fusion_allumage .
'''

# ---------------------------------------------------------------- Immersive Engineering : débuts

IE_DEBUTS = [
    q('ind_marteau', '', 'n', ie('hammer'), ("Le marteau d'ingénieur", "Engineer's Hammer"),
      ("Fer, bâtons et ficelle. C'est lui qui **forme les multiblocs**, plie les tôles et règle les machines. Immersive Engineering commence là.",
       "Iron, sticks and string. It **forms multiblocks**, shapes plates and configures machines. Immersive Engineering starts here.")),
    q('ind_manuel', 'ind_marteau', 'p', ie('manual'), ('Le manuel', "Engineer's Manual"),
      ("Un livre et un levier. Il montre chaque structure bloc par bloc : garde-le sur toi.",
       "A book and a lever. It shows every structure block by block: keep it with you.")),
    q('ind_cisaille', 'ind_marteau', 'p', ie('wirecutter'), ('La pince coupante', 'Wire Cutters'),
      ("Elle tire des fils à partir de tôles : la base de l'électricité.", "It draws wire from plates: the start of electricity.")),
    q('ind_tournevis', 'ind_marteau', 'p', ie('screwdriver'), ('Le tournevis', 'Screwdriver'),
      ("Il règle le sens des signaux de redstone des machines et des faces.", "It sets how machines react to redstone and configures sides.")),
    q('ind_tole', 'ind_marteau', 'p', ie('plate_iron', 16), ('Les tôles de fer', 'Iron Plates'),
      ("Un lingot et le marteau dans la grille donnent une tôle.", "An ingot and the hammer in the grid make a plate.")),
    q('ind_brique_four', 'ind_marteau', 'p', ie('cokebrick', 27), ('Les briques à coke', 'Coke Bricks'),
      ("Argile, grès et briques. Il t'en faut 27 pour le four à coke.", "Clay, sandstone and bricks. You need 27 for the coke oven.")),
    q('ind_four_coke', 'ind_brique_four', 'g', adv('main/mb_cokeoven'), ('Le four à coke', 'Coke Oven'),
      ("Un cube de 3x3x3, puis un coup de marteau au centre d'un côté. Il donne du **coke** et de la **créosote**.",
       "A 3x3x3 cube, then hammer the centre of a side. It yields **coke** and **creosote**."), icon=IE + 'cokebrick'),
    q('ind_coke', 'ind_four_coke', 'p', ie('coal_coke', 32), ('Le coke', 'Coal Coke'),
      ("Du charbon cuit sans air. Le combustible des hauts fourneaux.", "Coal baked without air. The fuel of blast furnaces.")),
    q('ind_bois_traite', 'ind_four_coke', 'n', ie('treated_wood_horizontal', 32), ('Le bois traité', 'Treated Wood'),
      ("Huit planches autour d'un seau de créosote. La charpente de la moitié du mod.",
       "Eight planks around a bucket of creosote. The frame of half the mod.")),
    q('ind_brique_fourneau', 'ind_marteau', 'p', ie('blastbrick', 27), ('Briques réfractaires', 'Blast Bricks'),
      ("Briques, briques du Nether et magma. Le Nether est nécessaire.", "Bricks, nether bricks and magma. You need the Nether.")),
    q('ind_haut_fourneau', 'ind_brique_fourneau ind_coke', 'g', adv('main/mb_blastfurnace'), ('Le haut fourneau', 'Blast Furnace'),
      ("27 briques réfractaires. Fer et coke dedans, **acier** et **scorie** dehors. Il se charge à la main.",
       "27 blast bricks. Iron and coke in, **steel** and **slag** out. Loaded by hand."), icon=IE + 'blastbrick'),
    q('ind_acier_ie', 'ind_haut_fourneau', 'n', ie('ingot_steel', 32), ("L'acier de forge", 'Forged Steel'),
      ("La scorie bouche le fourneau : retire-la. L'acier sert aux gros multiblocs.",
       "Slag clogs the furnace: clear it. Steel builds the big multiblocks.")),
    q('ind_etabli', 'ind_bois_traite ind_tournevis', 'n', ie('workbench'), ("L'établi", "Engineer's Workbench"),
      ("L'établi lit les **plans** : composants, cartouches, tubes, moules.",
       "The workbench reads **blueprints**: components, bullets, tubes, moulds.")),
    q('ind_plan', 'ind_etabli ind_tole', 'p', ie('blueprint'), ('Les plans', 'Blueprints'),
      ("Fer, teinture bleue et papier. Le plan des composants réduit leur coût.",
       "Iron, blue dye and paper. The component blueprint cuts their cost.")),
    q('ind_composant_fer', 'ind_plan', 'n', ie('component_iron', 8), ('Composants de fer', 'Iron Components'),
      ("La pièce mécanique de base de presque tout.", "The basic mechanical part of almost everything.")),
    q('ind_composant_acier', 'ind_acier_ie', 'p', ie('component_steel', 8), ("Composants d'acier", 'Steel Components'),
      ("Pour les grandes machines.", "For the big machines.")),
]
IE_DEBUTS_GRID = '''
. brique_fourneau . . haut_fourneau acier_ie composant_acier
. brique_four four_coke coke . . .
marteau manuel . bois_traite . . .
. cisaille . . etabli plan composant_fer
. tournevis . . . . .
. tole . . . . .
'''

# ---------------------------------------------------------------- Immersive Engineering : courant

IE_COURANT = [
    q('ind_courant', 'ind_bois_traite ind_cisaille', 'p', ('check',), ('Le courant', 'Electricity'),
      ("Produire, câbler, transformer, stocker : trois tensions, **LV**, **MV**, **HV**, à ne pas mélanger.",
       "Generate, wire, transform, store: three voltages, **LV**, **MV**, **HV**, never mix them."), icon=IE + 'wirecoil_copper'),
    q('ind_bobine_lv', 'ind_courant', 'p', ie('wirecoil_copper', 8), ('Les bobines LV', 'LV Wire Coils'),
      ("Quatre fils de cuivre et un bâton. Clic sur un premier bloc puis le second pour tendre le câble.",
       "Four copper wires and a stick. Click one block then another to string the cable.")),
    q('ind_connecteur', 'ind_courant', 'p', ie('connector_lv', 4), ('Connecteurs LV', 'LV Connectors'),
      ("Les prises du réseau.", "The sockets of the grid.")),
    q('ind_bobine_bloc', 'ind_bobine_lv', 'p', ie('coil_lv', 2), ('Les blocs de bobine', 'Coil Blocks'),
      ("Fer et bobines : la pièce des dynamos et des appareils.", "Iron and coils: used in dynamos and gadgets.")),
    q('ind_dynamo', 'ind_bobine_bloc ind_composant_fer', 'g', ie('dynamo'), ('La dynamo', 'Kinetic Dynamo'),
      ("Elle transforme la rotation en courant. Place-la derrière une roue ou un moulin.",
       "It turns rotation into power. Put it behind a wheel or windmill.")),
    q('ind_roue_eau', 'ind_dynamo', 'p', ie('watermill'), ('La roue à eau', 'Water Wheel'),
      ("Fais couler l'eau en demi-cercle autour. Jusqu'à trois côte à côte.",
       "Pour water in a half circle around it. Up to three side by side.")),
    q('ind_moulin', 'ind_dynamo', 'n', ie('windmill'), ('Le moulin', 'Windmill'),
      ("Dégage l'espace devant lui ; la pluie et l'orage le font tourner plus vite.",
       "Keep the front clear; rain and storms spin it faster.")),
    q('ind_voile', 'ind_moulin', 'p', ie('windmill_sail', 8), ('Les voiles', 'Windmill Sails'),
      ("De la toile de chanvre : ajoute-les au moulin pour plus de puissance.", "Hemp fabric: add them for more power.")),
    q('ind_accu', 'ind_connecteur', 'n', ie('capacitor_lv'), ("L'accumulateur", 'LV Accumulator'),
      ("La réserve du réseau. Au marteau, règle les faces : bleu entrée, orange sortie.",
       "The grid's buffer. Hammer the sides: blue input, orange output.")),
    q('ind_voltmetre', 'ind_connecteur', 'p', ie('voltmeter'), ('Le multimètre', 'Multimeter'),
      ("Il mesure charge et débit.", "It measures charge and flow.")),
    q('ind_radiateur', 'ind_accu ind_acier_ie', 'n', ie('furnace_heater'), ('Le chauffe-four', 'External Heater'),
      ("Collé à un four vanilla, il le chauffe avec l'énergie et le fait cuire plus vite.",
       "Against a vanilla furnace it heats it with power and speeds it up.")),
    q('ind_composant_elec', 'ind_bobine_lv ind_composant_fer', 'p', ie('component_electronic', 4), ('Composant électron.', 'Electronic Part'),
      ("Bois traité, quartz, redstone et fil d'électrum. Pour les machines qui décident.",
       "Treated wood, quartz, redstone and electrum wire. For machines that think.")),
    q('ind_brique_alliage', 'ind_courant', 'p', ie('alloybrick', 8), ('Le four à alliages', 'Alloy Kiln'),
      ("Huit briques en 2x2x2, un coup de marteau : cuivre et nickel font le constantan, or et argent l'électrum.",
       "Eight bricks in 2x2x2, a hammer blow: copper and nickel make constantan, gold and silver electrum.")),
    q('ind_electrum', 'ind_brique_alliage', 'n', ie('ingot_electrum', 8), ("L'électrum", 'Electrum'),
      ("Le métal des câbles MV.", "The metal of MV cables.")),
    q('ind_mv', 'ind_electrum ind_accu', 'n', [ie('wirecoil_electrum', 4), ie('connector_mv', 2)], ('La moyenne tension', 'Medium Voltage'),
      ("Des câbles plus gros pour les machines lourdes.", "Bigger cables for heavy machines.")),
    q('ind_transformateur', 'ind_mv', 'p', ie('transformer'), ('Le transformateur', 'Transformer'),
      ("Il relie deux tensions : LV d'un côté, MV de l'autre.", "It joins two voltages: LV on one side, MV on the other.")),
    q('ind_hv', 'ind_transformateur ind_acier_ie', 'g', [ie('wirecoil_steel', 4), ie('connector_hv', 2), ie('transformer_hv')], ('La haute tension', 'High Voltage'),
      ("Fils d'acier et d'aluminium : le transport à très fort débit.", "Steel and aluminium wire: very high throughput.")),
    q('ind_thermoelec', 'ind_mv', 'p', ie('thermoelectric_generator', 2), ('Thermoélectrique', 'Thermoelectrics'),
      ("Un fluide chaud d'un côté, un froid de l'autre, et le courant jaillit sans pièce mobile.",
       "Hot fluid on one side, cold on the other, and power flows with no moving part.")),
]
IE_COURANT_GRID = '''
courant bobine_lv bobine_bloc dynamo roue_eau . .
. . composant_elec . moulin voile .
. connecteur accu radiateur . . .
. . voltmetre . . . .
. brique_alliage electrum mv transformateur hv .
. . . . thermoelec . .
'''

# ---------------------------------------------------------------- Immersive Engineering : multiblocs

IE_MACHINES = [
    q('ind_pieces', 'ind_composant_acier ind_composant_fer', 'p', ('check',), ('Les grandes machines', 'Big Machines'),
      ("Chaque multibloc s'assemble à partir de tôles, d'échafaudages et de blocs d'ingénierie, puis d'un coup de marteau.",
       "Each multiblock is built from sheetmetal, scaffolding and engineering blocks, then a hammer blow."), icon=IE + 'light_engineering'),
    q('ind_tole_metal', 'ind_pieces', 'p', [ie('sheetmetal_iron', 16), ie('steel_scaffolding_standard', 8)], ('Tôles et échafaudages', 'Sheetmetal'),
      ("La peau et l'ossature des multiblocs.", "The skin and skeleton of multiblocks.")),
    q('ind_ingenierie', 'ind_tole_metal', 'n', [ie('light_engineering', 4), ie('rs_engineering', 2)], ("Blocs d'ingénierie", 'Engineering Blocks'),
      ("Les blocs mécaniques des petites et moyennes machines ; le bloc redstone les commande.",
       "The mechanical blocks of small and mid machines; the redstone block controls them.")),
    q('ind_ingenierie_lourde', 'ind_ingenierie', 'p', [ie('heavy_engineering', 2), ie('radiator', 2)], ('Ingénierie lourde', 'Heavy Engineering'),
      ("Acier et électrum pour les géants ; le radiateur refroidit le générateur diesel et les raffineries.",
       "Steel and electrum for giants; radiators cool the diesel generator and refineries.")),
    q('ind_presse', 'ind_ingenierie', 'g', adv('multiblocks/mb_metalpress'), ('La presse à métal', 'Metal Press'),
      ("Convoyeur, piston et bloc redstone. Un **moule** dans le piston décide : tôle, tige, fil, engrenage.",
       "Conveyors, a piston and redstone block. A **mould** in the piston decides: plate, rod, wire, gear."), icon=IE + 'mold_plate'),
    q('ind_moules', 'ind_presse ind_plan', 'p', [ie('mold_plate'), ie('mold_rod'), ie('mold_wire')], ('Les moules', 'Press Moulds'),
      ("Faits à l'établi avec un plan, des tôles d'acier et la pince.", "Made at the workbench with a blueprint, steel plates and the cutters.")),
    q('ind_convoyeurs', 'ind_pieces', 'p', ie('conveyor_basic', 16), ('Les convoyeurs', 'Conveyor Belts'),
      ("Fer, cuir et redstone. Ils portent objets et bestiaux. Le marteau les oriente.",
       "Iron, leather and redstone. They carry items and beasts. The hammer rotates them.")),
    q('ind_convoyeurs_speciaux', 'ind_convoyeurs', 'p', [ie('conveyor_extract', 2), ie('conveyor_splitter', 2), ie('conveyor_dropper', 2)], ('Convoyeurs spéciaux', 'Special Belts'),
      ("Extraire d'un coffre, partager le flux, faire tomber par le dessous.", "Extract from chests, split the flow, drop items below.")),
    q('ind_tri', 'ind_convoyeurs ind_composant_elec', 'p', [ie('sorter'), ie('item_batcher')], ('Tri et dosage', 'Sorting and Batching'),
      ("Le trieur répartit selon des filtres, le doseur libère des lots précis.", "The router sorts by filter, the batcher releases exact stacks.")),
    q('ind_broyeur_ie', 'ind_ingenierie_lourde', 'g', adv('multiblocks/mb_crusher'), ('Le concasseur', 'Crusher'),
      ("Il **double les minerais** en poudre. Tout ce qui ne se broie pas est détruit, et tout être vivant qui tombe dedans aussi.",
       "It **doubles ores** into dust. Anything uncrushable is destroyed, and so is any living thing that falls in."), icon=IE + 'heavy_engineering'),
    q('ind_electrode', 'ind_ingenierie_lourde', 'p', ie('dust_hop_graphite', 8), ('Le graphite HOP', 'HOP Graphite'),
      ("Poudre de coke compressée dans le presseur : elle devient les électrodes du four à arc.",
       "Coke dust pressed in the squeezer: it becomes arc furnace electrodes.")),
    q('ind_electrodes', 'ind_electrode', 'p', ie('graphite_electrode', 3), ('Les électrodes', 'Electrodes'),
      ("Cuis la poudre en lingot, puis façonne-le : à la presse (moule à tige) ou, en mieux, à l'établi avec un plan.",
       "Smelt the dust into an ingot, then shape it: rod mould in the press, or better at the workbench with a blueprint.")),
    q('ind_four_arc', 'ind_ingenierie_lourde ind_electrodes ind_hv', 'f', adv('multiblocks/mb_arcfurnace'), ('Le four à arc', 'Arc Furnace'),
      ("Le géant de la fonte : très rapide, plusieurs objets à la fois, en haute tension. Vide la scorie et remplace les électrodes usées.",
       "The giant smelter: very fast, several items at once, on high voltage. Empty the slag and replace worn electrodes."), icon=IE + 'graphite_electrode'),
    q('ind_assembleur_ie', 'ind_ingenierie ind_composant_elec', 'n', ie('logic_unit'), ("L'unité logique", 'Logic Unit'),
      ("Avec les circuits que tu programmes à la table à circuits, elle pilote la redstone de l'usine.",
       "With the circuits you program at the circuit table, it drives your factory's redstone.")),
    q('ind_cloche', 'ind_ingenierie', 'p', ie('cloche'), ('La cloche de jardin', 'Garden Cloche'),
      ("Eau et courant : les cultures poussent seules, plus vite avec de l'engrais.", "Water and power: crops grow on their own, faster with fertilizer.")),
    q('ind_chanvre', 'ind_cloche', 'p', ie('hemp_fiber', 32), ('Le chanvre', 'Industrial Hemp'),
      ("Ses graines tombent des herbes. La fibre donne ficelle et toile.", "Seeds drop from grass. Fiber gives string and fabric.")),
    q('ind_presseur', 'ind_ingenierie', 'n', adv('multiblocks/mb_squeezer'), ('Le presseur', 'Squeezer'),
      ("Il presse des graines en **huile végétale**, et la poudre de coke en graphite.", "It squeezes seeds into **plant oil**, and coke dust into graphite."),
      icon=IE + 'wooden_barrel'),
    q('ind_fermenteur', 'ind_presseur', 'p', adv('multiblocks/mb_fermenter'), ('Le fermenteur', 'Fermenter'),
      ("Fruits et légumes deviennent de l'**éthanol**.", "Fruit and vegetables become **ethanol**."), icon=IE + 'wooden_barrel'),
    q('ind_raffinerie', 'ind_fermenteur ind_ingenierie_lourde', 'g', adv('multiblocks/mb_refinery'), ('La raffinerie', 'Refinery'),
      ("Huile et éthanol, avec du salpêtre en catalyseur : le **biodiesel**.", "Plant oil and ethanol, saltpeter as catalyst: **biodiesel**."),
      icon=IE + 'radiator'),
    q('ind_diesel', 'ind_raffinerie', 'g', adv('multiblocks/mb_dieselgen'), ('Groupe diesel', 'Diesel Generator'),
      ("Une puissance énorme en haute tension, tant qu'on le ravitaille.", "Huge high-voltage power, as long as you keep it fed."),
      icon=IE + 'generator'),
]
IE_MACHINES_GRID = '''
. . . presse moules . .
. . . ingenierie_lourde broyeur_ie . .
. . . . electrode electrodes four_arc
pieces tole_metal ingenierie assembleur_ie . . .
. convoyeurs convoyeurs_speciaux . . . .
. . tri cloche chanvre . .
. . . presseur fermenteur raffinerie diesel
'''

# ---------------------------------------------------------------- Immersive Engineering : outils et armes

IE_OUTILS = [
    q('ind_outils', 'ind_etabli', 'p', ('check',), ("L'arsenal", 'The Arsenal'),
      ("Des outils lourds et des armes d'ingénieur, tous modifiables à l'établi.",
       "Heavy tools and engineer's weapons, all modifiable at the workbench."), icon=IE + 'drill'),
    q('ind_foreuse_tete', 'ind_outils ind_acier_ie', 'p', ie('drillhead_iron'), ('La tête de foreuse', 'Drill Head'),
      ("Elle fixe la vitesse, la taille et le niveau de minage ; l'enclume la répare.",
       "It sets speed, size and mining level; an anvil repairs it.")),
    q('ind_foreuse', 'ind_foreuse_tete ind_composant_acier', 'g', ie('drill'), ("La foreuse d'ingénieur", 'Mining Drill'),
      ("Une foreuse à **diesel** qui creuse une zone entière. Accroupi, un seul bloc.",
       "A **diesel** drill that clears an area. Sneak for a single block.")),
    q('ind_tete_acier', 'ind_foreuse', 'p', ie('drillhead_steel'), ('La tête en acier', 'Steel Drill Head'),
      ("Plus résistante, elle mine plus dur.", "Tougher, mines harder rock.")),
    q('ind_scie', 'ind_outils ind_composant_acier', 'p', [ie('buzzsaw'), ie('sawblade')], ('La scie circulaire', 'Buzzsaw'),
      ("Elle abat les arbres à grande vitesse.", "It fells trees at great speed.")),
    q('ind_revolver', 'ind_outils', 'n', ie('revolver'), ('Le revolver', 'Revolver'),
      ("Des cartouches variées, un barillet à charger accroupi. Attention, le tir attire les monstres.",
       "Varied cartridges, a drum loaded while sneaking. Beware, gunfire draws mobs.")),
    q('ind_douilles', 'ind_revolver ind_moules', 'p', ie('empty_casing', 16), ('Les douilles', 'Empty Casings'),
      ("Fabriquées à la presse à métal ou à l'établi.", "Made on the metal press or workbench.")),
    q('ind_cartouches', 'ind_douilles', 'n', ie('casull', 16), ('Les cartouches', 'Cartridges'),
      ("Douille, poudre et plomb. Il existe des balles perforantes, explosives, guidées...",
       "Casing, powder and lead. There are piercing, explosive and homing rounds too.")),
    q('ind_speedloader', 'ind_revolver', 'p', ie('speedloader'), ('Le chargeur rapide', 'Speedloader'),
      ("Il recharge le revolver en un instant.", "It reloads the revolver in a flash.")),
    q('ind_skyhook', 'ind_outils ind_composant_acier', 'p', ie('skyhook'), ('Le skyhook', 'Skyhook'),
      ("Accroche-toi à un câble et glisse le long de ta base.", "Hook a cable and zip across your base.")),
    q('ind_dorsale', 'ind_skyhook ind_accu', 'p', ie('powerpack'), ('La batterie dorsale', 'Powerpack'),
      ("Elle recharge outils et armure portés.", "It charges the tools and armour you carry.")),
    q('ind_railgun', 'ind_dorsale ind_hv', 'g', ie('railgun'), ('Le canon à rails', 'Railgun'),
      ("Des tiges lancées à très grande vitesse. Il demande un composant avancé et de gros accumulateurs.",
       "Rods launched at great speed. It needs an advanced part and big accumulators.")),
    q('ind_tesla', 'ind_hv ind_skyhook', 'p', ie('tesla_coil'), ('La bobine Tesla', 'Tesla Coil'),
      ("Elle foudroie ce qui s'approche de ta base.", "It zaps whatever comes near your base.")),
    q('ind_tourelles', 'ind_railgun', 'f', [ie('turret_gun'), ie('turret_chem')], ('Les tourelles', 'Turrets'),
      ("Des sentinelles à liste blanche ou noire, alimentées et activées par redstone.",
       "Sentries with a black or white list, powered and enabled by redstone.")),
    q('ind_carottier', 'ind_ingenierie', 'p', [ie('sample_drill'), ie('coresample')], ('Le carottier', 'Core Sample Drill'),
      ("Il prélève un échantillon du sous-sol et révèle les **veines** de minerai.",
       "It takes a core from the ground and reveals ore **veins**.")),
    q('ind_excavatrice', 'ind_carottier ind_ingenierie_lourde', 'g', adv('multiblocks/mb_excavator'), ("L'excavatrice", 'Excavator'),
      ("La roue à godets extrait des veines inaccessibles à la pioche, jusqu'à épuisement.",
       "The bucket wheel digs veins no pickaxe can reach, until they run dry."), icon=IE + 'bucket_wheel'),
    q('ind_cuve_silo', 'ind_ingenierie', 'p', [adv('multiblocks/mb_silo'), adv('multiblocks/mb_tank')], ('Silos et citernes', 'Silos and Tanks'),
      ("Le silo garde 41 472 objets d'un type, la citerne 512 seaux de fluide.",
       "The silo holds 41,472 of one item, the tank 512 buckets of fluid."), icon=IE + 'sheetmetal_iron'),
]
IE_OUTILS_GRID = '''
. foreuse_tete foreuse tete_acier . .
. scie . . . .
. revolver douilles cartouches . .
. . speedloader . . .
outils skyhook . . . .
. . dorsale railgun tourelles .
. . tesla . . .
. carottier excavatrice . . .
. cuve_silo . . . .
'''

# ---------------------------------------------------------------- Immersive Petroleum

PETROLE = [
    q('ind_petrole', 'ind_ingenierie_lourde ind_raffinerie', 'p', ('check',), ('Le pétrole', 'Petroleum'),
      ("Sous le socle rocheux dorment des **réservoirs** d'or noir. Trouver, forer, pomper, distiller.",
       "Beneath bedrock sleep **reservoirs** of black gold. Find, drill, pump, distil."), icon=IP + 'derrick'),
    q('ind_sismique', 'ind_petrole', 'n', ip('seismic_survey'), ('La prospection', 'Seismic Survey'),
      ("L'outil sismique dit ce qui dort sous tes pieds avant de construire la moindre tour.",
       "The seismic tool tells you what lies below before you raise a single tower.")),
    q('ind_projecteur', 'ind_petrole', 'p', ip('projector'), ('Le projecteur', 'Projector'),
      ("Il projette l'hologramme d'un multibloc à construire : finis les allers-retours au manuel.",
       "It projects a multiblock hologram to build against: no more flipping the manual.")),
    q('ind_derrick', 'ind_sismique', 'g', adv('main/mb_derrick', IP[:-1]), ('Le derrick', 'Derrick'),
      ("Il fore un **puits** avec de l'eau et des tuyaux posés à la main. Pas sous le niveau de la mer.",
       "It drills a **well** using water and hand-fed pipes. Not below water level."), icon=IP + 'derrick'),
    q('ind_pumpjack', 'ind_derrick', 'g', adv('main/mb_pumpjack', IP[:-1]), ('Le chevalet', 'Pumpjack'),
      ("Posé sur la tête de puits, il tire le brut lentement mais sûrement.", "Set on the wellhead, it lifts crude slowly but surely."),
      icon=IP + 'pumpjack'),
    q('ind_citerne_brut', 'ind_pumpjack', 'p', adv('main/mb_oiltank', IP[:-1]), ('La cuve à pétrole', 'Oil Tank'),
      ("1024 seaux par cuve, et les cuves voisines s'équilibrent.", "1024 buckets each, and neighbouring tanks level out."),
      icon=IP + 'oiltank'),
    q('ind_distillation', 'ind_pumpjack', 'g', adv('main/mb_distillationtower', IP[:-1]), ('La distillation', 'Distillation Tower'),
      ("Le brut se sépare en naphta, kérosène, diesel soufré et lubrifiant, avec du **bitume** en prime.",
       "Crude splits into naphtha, kerosene, sulfurized diesel and lubricant, plus **bitumen**."), icon=IP + 'distillation_tower'),
    q('ind_bitume', 'ind_distillation', 'p', ip('bitumen', 16), ('Le bitume', 'Bitumen'),
      ("Le résidu de la distillation : de l'asphalte ou du coke.", "The distillation residue: asphalt or coke.")),
    q('ind_asphalte', 'ind_bitume', 'p', ip('asphalt', 64), ("L'asphalte", 'Asphalt'),
      ("Bitume, gravier, sable et eau : une route où tu marches 20 % plus vite.", "Bitumen, gravel, sand and water: a road you walk 20% faster on.")),
    q('ind_coker', 'ind_distillation ind_hv', 'p', [adv('main/mb_cokerunit', IP[:-1]), ip('petcoke', 32)], ('Le coker', 'Coker'),
      ("Bitume et eau : du diesel soufré et du **coke de pétrole**, un excellent combustible pour le haut fourneau et l'acier du four à arc.",
       "Bitumen and water: sulfurized diesel and **petcoke**, a fine fuel for the blast furnace and arc furnace steel."),
      icon=IP + 'coker_unit'),
    q('ind_hydro', 'ind_distillation', 'p', adv('main/mb_hydrotreater', IP[:-1]), ('Raffinage haute pres.', 'Hydrotreater'),
      ("Il désulfure le diesel et craque les coupes : essence, plastiques et plus.", "It desulfurizes diesel and cracks fractions: gasoline, plastics and more."),
      icon=IP + 'hydrotreater'),
    q('ind_paraffine', 'ind_distillation', 'p', ip('oil_can'), ('La burette', 'Lubricant Can'),
      ("Le lubrifiant accélère le chevalet, le concasseur et d'autres machines lourdes d'un quart.",
       "Lubricant speeds up the pumpjack, crusher and other heavy machines by a quarter.")),
    q('ind_lubrif', 'ind_paraffine', 'p', ip('auto_lubricator'), ('Graisseur auto', 'Auto Lubricator'),
      ("Il huile tout seul la machine à côté de laquelle on le pose.", "It oils the machine it sits next to on its own.")),
    q('ind_torche', 'ind_distillation', 'p', ip('flarestack'), ('La torchère', 'Flarestack'),
      ("Elle brûle les surplus pour que la distillation ne bloque pas. Ne marche pas dessus.",
       "It burns off excess so distillation never stalls. Don't stand on it.")),
    q('ind_generateur_portable', 'ind_distillation', 'p', ip('gas_generator'), ('Générateur portable', 'Portable Generator'),
      ("Du courant LV ou MV à partir de carburant, et il se déplace rempli.", "LV or MV power from fuel, and it moves full.")),
    q('ind_hors_bord', 'ind_generateur_portable', 'p', ip('speedboat'), ('Le hors-bord', 'Motorboat'),
      ("Le bateau à moteur : file sur l'eau, et ajoute des améliorations à l'établi.", "The motorboat: race across water and fit upgrades at the workbench.")),
    q('ind_molotov', 'ind_hydro', 'p', ip('molotov'), ('Le cocktail', 'Molotov'),
      ("Une bouteille d'essence et un chiffon. Allume avec un briquet en main secondaire.",
       "A bottle of gasoline and a rag. Light it with flint and steel in your off hand.")),
]
PETROLE_GRID = '''
petrole sismique derrick pumpjack citerne_brut . .
. projecteur . . . generateur_portable hors_bord
. . . . distillation bitume asphalte
. . . . . coker torche
. . . . . hydro molotov
. . . . . paraffine lubrif
'''

CHAPTERS = [
    chapter('industrie_mek_fondations', 20, MK + 'metallurgic_infuser', ('Mekanism : fondations', 'Mekanism: Foundations'),
            ("De l'osmium au circuit d'élite : les premières machines des Skyzer.", 'From osmium to elite circuits: the first Skyzer machines.'),
            MEK_DEBUTS, MEK_DEBUTS_GRID, 'ind_'),
    chapter('industrie_mek_energie', 21, MG + 'solar_generator', ('Mekanism : énergie', 'Mekanism: Power'),
            ('Produire, transporter et stocker le courant.', 'Generate, carry and store power.'),
            MEK_ENERGIE, MEK_ENERGIE_GRID, 'ind_'),
    chapter('industrie_mek_minerais', 22, MK + 'chemical_crystallizer', ('Mekanism : minerais', 'Mekanism: Ores'),
            ('Du double au quintuple rendement.', 'From double to fivefold yield.'),
            MEK_MINERAIS, MEK_MINERAIS_GRID, 'ind_'),
    chapter('industrie_mek_chimie', 23, MK + 'hdpe_sheet', ('Mekanism : chimie', 'Mekanism: Chemistry'),
            ('Gaz, fluides, saumure et plastique.', 'Gases, fluids, brine and plastic.'),
            MEK_CHIMIE, MEK_CHIMIE_GRID, 'ind_'),
    chapter('industrie_mek_logistique', 24, MK + 'digital_miner', ('Mekanism : logistique', 'Mekanism: Logistics'),
            ('Transport, usines, mine et téléportation.', 'Transport, factories, mining and teleporting.'),
            MEK_LOGISTIQUE, MEK_LOGISTIQUE_GRID, 'ind_'),
    chapter('industrie_mek_equipement', 25, MK + 'mekasuit_bodyarmor', ('Mekanism : équipement', 'Mekanism: Gear'),
            ('Du paxel à la MekaSuit.', 'From paxel to MekaSuit.'),
            MEK_EQUIPEMENT, MEK_EQUIPEMENT_GRID, 'ind_'),
    chapter('industrie_mek_nucleaire', 26, MG + 'fission_reactor_casing', ('Mekanism : fission', 'Mekanism: Fission'),
            ('Uranium, réacteur à fission et turbine.', 'Uranium, fission reactor and turbine.'),
            MEK_NUCLEAIRE, MEK_NUCLEAIRE_GRID, 'ind_'),
    chapter('industrie_mek_etoiles', 27, MK + 'pellet_antimatter', ('Mekanism : étoiles', 'Mekanism: Stars'),
            ('Antimatière et fusion.', 'Antimatter and fusion.'),
            MEK_ETOILES, MEK_ETOILES_GRID, 'ind_'),
    chapter('industrie_ie_forge', 30, IE + 'hammer', ('La forge des ingénieurs', "The Engineers' Forge"),
            ('Immersive Engineering : marteau, coke, acier.', 'Immersive Engineering: hammer, coke, steel.'),
            IE_DEBUTS, IE_DEBUTS_GRID, 'ind_'),
    chapter('industrie_ie_courant', 31, IE + 'dynamo', ('Fils et courant', 'Wires and Power'),
            ('Dynamos, câbles et tensions.', 'Dynamos, cables and voltages.'),
            IE_COURANT, IE_COURANT_GRID, 'ind_'),
    chapter('industrie_ie_machines', 32, IE + 'heavy_engineering', ('Les multiblocs', 'Multiblocks'),
            ("Les grandes machines d'Immersive Engineering.", "Immersive Engineering's great machines."),
            IE_MACHINES, IE_MACHINES_GRID, 'ind_'),
    chapter('industrie_ie_outils', 33, IE + 'drill', ("L'arsenal d'ingénieur", "Engineer's Arsenal"),
            ('Foreuses, armes, tourelles et excavation.', 'Drills, weapons, turrets and excavation.'),
            IE_OUTILS, IE_OUTILS_GRID, 'ind_'),
    chapter('industrie_petrole', 34, IP + 'pumpjack', ("L'or noir", 'Black Gold'),
            ('Immersive Petroleum : du puits au réservoir.', 'Immersive Petroleum: from well to tank.'),
            PETROLE, PETROLE_GRID, 'ind_'),
]
