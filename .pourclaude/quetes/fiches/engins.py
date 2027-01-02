from fiche import chapter, quest as q

# Objets sans recette lisible par le contrôle, mais obtenables :
SOURCES = [
    # Create Connected : recettes « forge:conditional », que pack.py ne lit pas (fonctions activées dans la config)
    'create_connected:brake', 'create_connected:brass_chute', 'create_connected:brass_gearbox',
    'create_connected:centrifugal_clutch', 'create_connected:crank_wheel', 'create_connected:dashboard',
    'create_connected:empty_fan_catalyst', 'create_connected:fan_splashing_catalyst',
    'create_connected:fluid_vessel', 'create_connected:inventory_access_port', 'create_connected:inventory_bridge',
    'create_connected:item_silo', 'create_connected:kinetic_battery', 'create_connected:overstress_clutch',
    'create_connected:sequenced_pulse_generator', 'create_connected:six_way_gearbox',
    'create_connected:linked_transmitter',
    # minerai du monde normal, en profondeur (biome_modifier du mod)
    'create_better_motors:raw_reggarfonite',
    # pièces de canon : coulées dans un moule puis forées (recettes « block_recipes » du mod)
    'createbigcannons:cast_iron_cannon_end', 'createbigcannons:cast_iron_cannon_chamber',
    'createbigcannons:cast_iron_cannon_barrel', 'createbigcannons:cast_iron_sliding_breech',
    'createbigcannons:cast_iron_autocannon_barrel', 'createbigcannons:cast_iron_autocannon_breech',
    'createbigcannons:cast_iron_autocannon_recoil_spring', 'createbigcannons:bronze_cannon_barrel',
    'createbigcannons:steel_cannon_barrel',
    # pétrole et carburants : fluides mis en seau
    'createdieselgenerators:crude_oil_bucket', 'createdieselgenerators:diesel_bucket',
    'createdieselgenerators:gasoline_bucket', 'createdieselgenerators:plant_oil_bucket',
    'createdieselgenerators:ethanol_bucket', 'createdieselgenerators:biodiesel_bucket',
    # Car : graines tirées des hautes herbes, plante cultivée, puis produits de ses machines
    'car:canola_seeds', 'car:canola', 'car:canola_cake', 'car:bio_diesel_bucket', 'car:methanol_bucket',
    # MTS : pièces montées aux établis du mod (liste de matériaux des packs, format propre)
    'mts:mtsofficialpack.engineamci4', 'mts:mtsofficialpack.wheelsmall', 'mts:mtsofficialpack.propellersmall2blade',
    'mts:mtsofficialpack.enginelycomingo360',
    # TaCZ : armes, munitions et accessoires sortent de l'établi d'armurier (recettes propres au mod)
    'tacz:modern_kinetic_gun', 'tacz:ammo', 'tacz:attachment',
    # SecurityCraft : blocs renforcés faits au renforceur ; claviers montés dans le monde (clic droit)
    'securitycraft:reinforced_stone', 'securitycraft:reinforced_cobblestone', 'securitycraft:reinforced_iron_block',
    'securitycraft:reinforced_hopper', 'securitycraft:reinforced_dispenser', 'securitycraft:keypad',
    'securitycraft:keypad_chest',
]


def it(name, n=1):
    return ('item', name, n)


def c(name, n=1):
    return ('item', 'create:' + name, n)


def ca(name, n=1):
    return ('item', 'createaddition:' + name, n)


def bm(name, n=1):
    return ('item', 'create_better_motors:' + name, n)


def cd(name, n=1):
    return ('item', 'createdieselgenerators:' + name, n)


def cn(name, n=1):
    return ('item', 'create_connected:' + name, n)


def ei(name, n=1):
    return ('item', 'create_enchantment_industry:' + name, n)


def bc(name, n=1):
    return ('item', 'createbigcannons:' + name, n)


def rd(name, n=1):
    return ('item', 'create_radar:' + name, n)


def lb(name, n=1):
    return ('item', 'light_bulb_addon_create_crafts_and__addions:' + name, n)


def mtr(name, n=1):
    return ('item', 'mtr:' + name, n)


def car(name, n=1):
    return ('item', 'car:' + name, n)


def mts(name, n=1):
    return ('item', 'mts:mts.' + name, n)


def op(name, n=1):
    return ('item', 'mts:mtsofficialpack.' + name, n)


def ll(name, n=1):
    return ('item', 'littlelogistics:' + name, n)


def tz(name, n=1):
    return ('item', 'tacz:' + name, n)


def tt(name, n=1):
    return ('item', 'tacz_turrets:' + name, n)


def ma(name, n=1):
    return ('item', 'megasarms:' + name, n)


def sc(name, n=1):
    return ('item', 'securitycraft:' + name, n)


# --------------------------------------------------------------------------------------------------------------
ELECTRICITE = [
    q('eng_el_base', '', 'p', [c('mechanical_press'), c('mechanical_mixer'), c('basin'), c('blaze_burner')], ("De la roue au courant", "Wheel to Wire"),
      ("Tu sais faire tourner des arbres et presser des tôles. **Create Crafts & Additions** va plus loin : changer la rotation en électricité (FE) et l'inverse. Prépare la presse, le mixeur, le bassin et le brûleur à Blaze.",
       "You can spin shafts and press sheets. **Create Crafts & Additions** goes further: turn rotation into power (FE) and back. Ready the press, mixer, basin and blaze burner.")),
    q('eng_el_laminoir', 'eng_el_base', 'n', ca('rolling_mill'), ("Le laminoir", "Rolling Mill"),
      ("Une tôle de fer, un arbre, de l'alliage et un carter d'andésite. Fais-le tourner : il étire les lingots en **tiges** et les plaques en **fils**.",
       "An iron sheet, a shaft, alloy and an andesite casing. Spin it: it draws ingots into **rods** and plates into **wires**.")),
    q('eng_el_tiges', 'eng_el_laminoir', 'p', [ca('iron_rod', 8), ca('copper_rod', 8)], ("Les tiges", "Rods"),
      ("Passe des lingots de fer et de cuivre au laminoir. Les tiges entrent dans les moteurs, les connecteurs et l'accumulateur.",
       "Run iron and copper ingots through the mill. Rods go into motors, connectors and the accumulator.")),
    q('eng_el_fils', 'eng_el_laminoir', 'p', [ca('copper_wire', 8), ca('copper_spool', 2)], ("Fils et bobines", "Wires and Spools"),
      ("Cette fois ce sont des **tôles** qu'il faut passer au laminoir. Enroulé sur une bobine (tôle de fer et pépite), le fil sert à **tirer les câbles** et entre dans les moteurs.",
       "This time feed **sheets** into the mill. Wound on a spool (iron sheet and nugget), wire **strings cables** and goes into motors.")),
    q('eng_el_condensateur', 'eng_el_base', 'p', ca('capacitor', 2), ("Le condensateur", "Capacitor"),
      ("Une tôle de zinc, une tôle de cuivre et une torche de redstone. Presque toutes les machines électriques en demandent.",
       "A zinc sheet, a copper sheet and a redstone torch. Nearly every electric machine needs one.")),
    q('eng_el_crafteur', 'eng_el_base', 'p', [c('mechanical_crafter', 3), c('spout')], ("L'atelier de précision", "Precision Bench"),
      ("Les grosses pièces électriques se montent sur une grille de **crafteurs mécaniques**, en laiton. Le bec verseur servira aux pièces avancées.",
       "Big electric parts are built on a grid of **mechanical crafters**, made of brass. The spout will serve the advanced parts.")),
    q('eng_el_connecteur', 'eng_el_tiges', 'p', ca('connector', 4), ("Les connecteurs", "Connectors"),
      ("Pose-les contre les machines et relie-les avec une bobine, jusqu'à 16 blocs. La clé à molette choisit si le connecteur pousse ou tire le courant.",
       "Place them on machines and link them with a spool, up to 16 blocks. The wrench sets whether a connector pushes or pulls power.")),
    q('eng_el_alternateur', 'eng_el_crafteur eng_el_fils eng_el_condensateur', 'g', ca('alternator'), ("L'alternateur", "Alternator"),
      ("Il transforme la rotation en FE : à 256 tr/min il fournit 360 FE/t. Nourris-le avec tes roues à eau ou ta machine à vapeur, et l'énergie du pack est à toi.",
       "It turns rotation into FE: at 256 RPM it yields 360 FE/t. Feed it with water wheels or a steam engine and power is yours.")),
    q('eng_el_moteur', 'eng_el_alternateur', 'g', ca('electric_motor'), ("Le moteur électrique", "Electric Motor"),
      ("L'inverse de l'alternateur : du FE, il fait de la rotation, avec une vitesse réglable jusqu'à 256 tr/min. De quoi animer une usine loin de toute rivière.",
       "The alternator in reverse: FE becomes rotation, with adjustable speed up to 256 RPM. Run a factory far from any river.")),
    q('eng_el_accumulateur', 'eng_el_connecteur eng_el_crafteur', 'n', ca('modular_accumulator', 2), ("L'accumulateur", "Accumulator"),
      ("Une batterie qui grandit quand tu en empiles plusieurs. Elle garde le courant pour les heures de pointe.",
       "A battery that grows as you stack blocks. It stores power for peak hours.")),
    q('eng_el_interface', 'eng_el_accumulateur', 'p', ca('portable_energy_interface', 2), ("Courant sur les convois", "Moving Power"),
      ("Comme l'interface portable des objets, mais pour l'énergie : elle recharge les machines d'un convoi en marche.",
       "Like the portable storage interface, but for energy: it charges a moving contraption.")),
    q('eng_el_tesla', 'eng_el_accumulateur eng_el_moteur', 'n', ca('tesla_coil'), ("La bobine Tesla", "Tesla Coil"),
      ("Alimentée en FE, elle **charge** les objets posés sous elle, par exemple le cuivre pour l'oxyder. Reste à bonne distance quand elle s'active.",
       "Powered with FE, it **charges** items below it, such as ageing copper. Keep your distance when it fires.")),
    q('eng_el_grand', 'eng_el_connecteur', 'p', ca('large_connector', 2), ("Le grand connecteur", "Large Connector"),
      ("Tige d'or ou d'électrum, alliage et boule de slime. Il porte 5000 FE/t sur 32 blocs : la ligne principale de ta base.",
       "Gold or electrum rod, alloy and a slimeball. It carries 5000 FE/t over 32 blocks: your base's main line.")),
    q('eng_el_multimetre', 'eng_el_base', 'p', bm('multimeter'), ("Le multimètre", "Multimeter"),
      ("Un compte-tours et un mesureur de contrainte réunis en un seul bloc : la surveillance du réseau à la façon de **Better Motors**.",
       "A speedometer and a stressometer in one block: network monitoring the **Better Motors** way.")),
    q('eng_el_lave', 'eng_el_moteur', 'n', [bm('raw_reggarfonite', 8), c('spout'), bm('lava_tube', 2)], ("Le tube à lave", "Lava Tube"),
      ("La **reggarfonite** se mine dans l'ardoise des abîmes. Il te faut aussi du quartz rose rempli de lave au **bec verseur**, poli au papier de verre, puis monté sur une tôle de reggarfonite : le tube à lave.",
       "Mine **reggarfonite** in deepslate. Then fill rose quartz with lava at the **spout**, sand it and mount it on a reggarfonite sheet: the lava tube.")),
    q('eng_el_demarreur', 'eng_el_lave', 'f', [bm('starter_motor'), bm('basic_motor')], ("Les moteurs renforcés", "Reinforced Motors"),
      ("Moteur électrique, tube à lave, laiton et reggarfonite donnent le **Starter** ; avec un bloc de fer et une bobine d'or, le **Basic**. La gamme continue jusqu'aux **Hardened** et au-delà.",
       "Electric motor, lava tube, brass and reggarfonite make the **Starter**; add an iron block and gold spool for the **Basic**. The line goes on to **Hardened** and beyond.")),
]

# --------------------------------------------------------------------------------------------------------------
DIESEL = [
    q('eng_di_atelier', '', 'p', [c('mechanical_press'), c('mechanical_mixer'), c('basin'), c('blaze_burner')], ("L'or noir", "Black Gold"),
      ("Sous certains morceaux du monde dort du **pétrole brut**. Pour l'exploiter, prépare l'outillage de Create : presse, mixeur, bassin et brûleur à Blaze.",
       "Under some chunks sleeps **crude oil**. To exploit it, ready the Create tools: press, mixer, basin and blaze burner.")),
    q('eng_di_scanner', 'eng_di_atelier', 'n', [c('mechanical_crafter', 3), c('deployer'), cd('oil_scanner')], ("Le détecteur", "Oil Scanner"),
      ("Clic droit pour sonder. Marche jusqu'à ce qu'il annonce une nappe : c'est là que tu bâtiras ta pompe. Monte aussi des crafteurs mécaniques et un déployeur pour la suite.",
       "Right-click to scan. Walk until it reports a deposit: that is where you build your pump. Set up mechanical crafters and a deployer too.")),
    q('eng_di_derrick', 'eng_di_scanner', 'n', [cd('pumpjack_bearing', 2), cd('pumpjack_crank'), cd('pumpjack_head'), cd('pumpjack_hole')], ("Le puits", "The Well"),
      ("Deux paliers, une manivelle (aux crafteurs), la tête et la bouche de puits. Colle le balancier à la super-glu, creuse sous la tête et descends un tuyau droit jusqu'à la bedrock.",
       "Two bearings, a crank (on crafters), the head and the hole. Super-glue the beam, dig below the head and run a straight pipe down to bedrock.")),
    q('eng_di_brut', 'eng_di_derrick', 'g', cd('crude_oil_bucket'), ("Le premier baril", "First Barrel"),
      ("Assemble le balancier, fais-le tourner, puis tire le pétrole avec une **pompe mécanique**. Remplis un seau : l'ère du moteur à explosion commence.",
       "Assemble the beam, spin it, then draw the oil with a **mechanical pump**. Fill a bucket: the age of engines begins.")),
    q('eng_di_baril', 'eng_di_brut', 'p', [cd('oil_barrel', 2), cd('canister')], ("Stocker le pétrole", "Barrels"),
      ("Le baril se pose couché ou debout ; le bidon garde son contenu quand on le ramasse.",
       "Barrels sit upright or flat; the canister keeps its contents when picked up.")),
    q('eng_di_distillation', 'eng_di_brut', 'g', [cd('distillation_controller'), cd('diesel_bucket'), cd('gasoline_bucket')], ("La distillation", "Distillation"),
      ("Applique le contrôleur sur une cuve Create, chauffe la base au brûleur et pompe le brut par le bas : la tour sépare **diesel** (plus de couple) et **essence** (brûle plus chaud). Surchauffée, elle rend plus.",
       "Apply the controller to a Create tank, heat the base with a burner and pump crude in at the bottom: the tower splits **diesel** (more torque) and **gasoline** (burns hotter). Superheat yields more.")),
    q('eng_di_moteur', 'eng_di_distillation', 'g', cd('diesel_engine'), ("Le moteur diesel", "Diesel Engine"),
      ("Compact et puissant : 96 tr/min et 6144 su au diesel. Il remplace des rangées entières de roues à eau.",
       "Compact and strong: 96 RPM and 6144 su on diesel. It replaces whole rows of water wheels.")),
    q('eng_di_silencieux', 'eng_di_moteur', 'p', [cd('engine_silencer'), cd('engine_turbocharger')], ("Silence et turbo", "Upgrades"),
      ("Clic droit sur le moteur : le silencieux le fait taire, le turbocompresseur le rend plus rapide.",
       "Right-click the engine: the silencer quiets it, the turbocharger makes it faster.")),
    q('eng_di_modulaire', 'eng_di_moteur', 'n', cd('large_diesel_engine', 2), ("Le moteur modulaire", "Modular Engine"),
      ("Des blocs qu'on enchaîne sur un même axe : la puissance s'additionne avec leur nombre.",
       "Blocks chained on one axis: stress capacity adds up with each one.")),
    q('eng_di_geant', 'eng_di_moteur', 'f', cd('huge_diesel_engine', 2), ("Le moteur géant", "Huge Engine"),
      ("Bâti à partir d'une machine à vapeur : 224 tr/min et 16384 su au diesel. Le cœur d'un complexe industriel.",
       "Built from a steam engine: 224 RPM and 16384 su on diesel. The heart of an industrial complex.")),
    q('eng_di_fermenteur', 'eng_di_atelier', 'p', [cd('basin_lid'), cd('bulk_fermenter')], ("La fermentation", "Fermenting"),
      ("Un couvercle sur un bassin, ou le grand fermenteur : ils transforment liquides et végétaux avec le temps.",
       "A lid on a basin, or the bulk fermenter: they turn liquids and plants over time.")),
    q('eng_di_vegetal', 'eng_di_fermenteur', 'n', [cd('plant_oil_bucket'), cd('ethanol_bucket')], ("La voie végétale", "Plant Route"),
      ("Compacte des graines pour l'**huile végétale** ; fermente des végétaux avec de la poudre d'os pour l'**éthanol**. Aucun puits nécessaire.",
       "Compact seeds for **plant oil**; ferment crops with bone meal for **ethanol**. No well needed.")),
    q('eng_di_biodiesel', 'eng_di_vegetal', 'g', cd('biodiesel_bucket'), ("Le biodiesel", "Biodiesel"),
      ("Huile végétale et éthanol au mixeur. Un carburant renouvelable, accepté aussi par les véhicules **Immersive Vehicles**.",
       "Plant oil and ethanol in the mixer. A renewable fuel that **Immersive Vehicles** engines accept too.")),
    q('eng_di_bruleur', 'eng_di_distillation', 'p', cd('burner'), ("Le brûleur à fuel", "Liquid Burner"),
      ("Une source de chaleur pour le bassin, nourrie au liquide inflammable : plus de Blaze à gaver.",
       "A basin heat source fed with flammable liquid: no more feeding Blazes.")),
    q('eng_di_lance', 'eng_di_brut', 'p', cd('chemical_sprayer'), ("La lance chimique", "Chemical Sprayer"),
      ("Remplie au bec verseur, elle projette n'importe quel fluide. Avec un briquet par-dessus, elle devient un lance-flammes.",
       "Filled at a spout, it sprays any fluid. Add a lighter and it becomes a flamethrower.")),
    q('eng_di_asphalte', 'eng_di_brut', 'p', cd('asphalt_block', 16), ("L'asphalte", "Asphalt"),
      ("Gravier, sable et pétrole chauffés au mixeur : de vraies routes pour tes véhicules.",
       "Gravel, sand and crude heated in the mixer: real roads for your vehicles.")),
]

# --------------------------------------------------------------------------------------------------------------
CONNECTE = [
    q('eng_co_entree', '', 'p', [c('andesite_casing'), c('mechanical_press'), c('mechanical_mixer'), c('basin'), c('blaze_burner')], ("Create Connected", "Create Connected"),
      ("Un carnet de pièces qui manquaient à l'atelier : des boîtes de renvoi plus malignes, des embrayages intelligents, des batteries de rotation. Commence avec un carter d'andésite et l'outillage du laiton.",
       "A set of parts the workshop was missing: smarter gearboxes, clever clutches, rotation batteries. Start with an andesite casing and the brass tools.")),
    q('eng_co_atelier', 'eng_co_entree', 'p', c('deployer'), ("Le déployeur", "Deployer"),
      ("Les pièces avancées passent par l'assemblage séquencé ou le laiton : il te faut un **déployeur**.",
       "Advanced parts go through sequenced assembly or brass: you need a **deployer**.")),
    q('eng_co_manivelle', 'eng_co_entree', 'p', cn('crank_wheel'), ("La roue à manivelle", "Crank Wheel"),
      ("Un engrenage sur une manivelle : on tourne à la main et l'on change de sens selon le clic.",
       "A cog on a crank: turn it by hand, either way.")),
    q('eng_co_frein', 'eng_co_atelier', 'p', cn('brake'), ("Le frein", "Brake"),
      ("Sous signal de redstone, il surcharge volontairement le réseau et l'arrête net.",
       "With redstone it deliberately overstresses the network and stops it dead.")),
    q('eng_co_rapport', 'eng_co_atelier', 'n', cn('six_way_gearbox'), ("La boîte à six faces", "6-way Gearbox"),
      ("Un arbre sur chacune des six faces ; le haut et le bas tournent à demi-vitesse.",
       "A shaft on all six sides; top and bottom run at half speed.")),
    q('eng_co_centrifuge', 'eng_co_frein', 'p', cn('centrifugal_clutch'), ("Embrayage centrifuge", "Centrifugal Clutch"),
      ("Il ne transmet qu'à partir d'une vitesse réglable. Parfait pour protéger les machines lentes.",
       "It only engages above a set speed. Ideal to protect slow machines.")),
    q('eng_co_surcharge', 'eng_co_frein', 'n', [c('electron_tube', 1), cn('overstress_clutch')], ("Le disjoncteur", "Overstress Clutch"),
      ("Quand le réseau est surchargé, il se désaccouple après un délai ; un coup de clé le réarme. Finies les usines figées.",
       "When the network overstresses, it disengages after a delay; a wrench resets it. No more frozen factories.")),
    q('eng_co_laiton', 'eng_co_rapport', 'n', [c('rotation_speed_controller'), cn('brass_gearbox')], ("La boîte de laiton", "Brass Gearbox"),
      ("Chacune des quatre faces choisit son sens de rotation. Il faut d'abord le **régulateur de vitesse**.",
       "Each of its four sides picks its own direction. Needs the **speed controller** first.")),
    q('eng_co_batterie', 'eng_co_surcharge', 'g', [c('precision_mechanism', 1), cn('kinetic_battery')], ("La batterie cinétique", "Kinetic Battery"),
      ("Elle stocke de la contrainte : elle se charge quand tu as du surplus et la rend plus tard. Chargée, elle se déplace même en objet.",
       "It stores stress: charge it on surplus, release later. A full one keeps its charge as an item.")),
    q('eng_co_silo', 'eng_co_atelier', 'p', cn('item_silo', 4), ("Le silo", "Item Silo"),
      ("La réserve de Create, mais **verticale**.", "Create's item vault, but **vertical**.")),
    q('eng_co_cuve', 'eng_co_entree', 'p', cn('fluid_vessel', 4), ("La cuve couchée", "Fluid Vessel"),
      ("Une cuve horizontale, pratique sous un plafond bas ; moins efficace en chaudière.",
       "A horizontal tank for low ceilings; weaker as a boiler.")),
    q('eng_co_pont', 'eng_co_silo', 'p', [c('brass_casing', 1), cn('inventory_access_port', 2), cn('inventory_bridge')], ("Le pont de stockage", "Inventory Bridge"),
      ("Le port prolonge l'accès d'un coffre dans un recoin ; le pont en réunit deux et trie par filtre.",
       "The access port extends a chest's reach; the bridge joins two and routes by filter.")),
    q('eng_co_goulotte', 'eng_co_pont', 'p', cn('brass_chute', 2), ("La goulotte express", "Brass Chute"),
      ("Jusqu'à 64 objets d'un coup : le goulet des grandes usines disparaît.",
       "Up to 64 items at once: no more chute bottleneck.")),
    q('eng_co_puce', 'eng_co_surcharge', 'n', cn('control_chip'), ("La puce de contrôle", "Control Chip"),
      ("Assemblage séquencé sur tôle d'or : redstone et tube à électrons, trois passages au déployeur et à la presse.",
       "Sequenced assembly on a golden sheet: redstone and electron tube, three passes of deployer and press.")),
    q('eng_co_pulsation', 'eng_co_puce', 'p', cn('sequenced_pulse_generator'), ("Le métronome", "Pulse Generator"),
      ("Il émet des signaux selon une liste d'instructions : le chef d'orchestre d'une chaîne automatique.",
       "It emits signals from a timed list: the conductor of an automated line.")),
    q('eng_co_tableau', 'eng_co_puce', 'p', [c('display_board', 2), cn('dashboard', 2)], ("Les tableaux de bord", "Dashboards"),
      ("Mini-écrans de quatre lignes, écrits à l'aide d'un presse-papiers ou d'une source d'affichage.",
       "Four-line mini screens, written with a clipboard or a display source.")),
    q('eng_co_catalyseur', 'eng_co_atelier', 'n', [c('encased_fan'), c('spout'), cn('empty_fan_catalyst'), cn('fan_splashing_catalyst')], ("Catalyseurs", "Fan Catalysts"),
      ("Une cage de laiton remplie de matière : placée devant le ventilateur, elle lave sans eau qui déborde. Il en existe pour la fumée, la fonte et le hantage.",
       "A brass cage filled with material: put it before a fan to wash without spilling water. There are ones for smoking, blasting and haunting.")),
    q('eng_co_livre', 'eng_co_catalyseur', 'n', ei('disenchanter'), ("Le désenchanteur", "Disenchanter"),
      ("**Enchantment Industry** : il retire les enchantements et les change en **expérience liquide** ; debout dessus, tu y verses la tienne.",
       "**Enchantment Industry**: strips enchantments into **liquid experience**; stand on it to store your own XP.")),
    q('eng_co_enchanteur', 'eng_co_livre', 'g', [c('blaze_burner'), ei('enchanting_guide')], ("L'enchanteur à Blaze", "Blaze Enchanter"),
      ("Accroupi, clic droit avec le guide sur un brûleur à Blaze : il enchante à la chaîne avec ton expérience liquide. Règle d'abord le guide.",
       "Sneak right-click a blaze burner with the guide: it enchants in series using liquid XP. Configure the guide first.")),
    q('eng_co_imprimante', 'eng_co_livre', 'n', ei('printer'), ("L'imprimante", "Printer"),
      ("Elle recopie les livres enchantés avec de l'expérience liquide. La bibliothèque des Comptoirs n'a plus de secret.",
       "It copies enchanted books using liquid experience. No more rare books.")),
]

# --------------------------------------------------------------------------------------------------------------
CANONS = [
    q('eng_ca_atelier', '', 'p', [c('mechanical_press'), c('mechanical_saw'), c('mechanical_mixer'), c('basin'), c('blaze_burner')], ("La forge des canons", "Cannon Foundry"),
      ("**Big Cannons** : des canons qu'on fond, qu'on fore et qu'on charge bloc par bloc. Il te faut la presse, la scie, le mixeur, le bassin et le brûleur à Blaze.",
       "**Big Cannons**: cannons you cast, bore and load block by block. You need the press, saw, mixer, basin and blaze burner.")),
    q('eng_ca_fonte', 'eng_ca_atelier', 'n', bc('cast_iron_ingot', 16), ("La fonte", "Cast Iron"),
      ("Les lingots de fonte se **compactent** à partir de métal fondu. C'est le premier métal des canons, fragile mais bon marché.",
       "Cast iron ingots are **compacted** from molten metal. It is the first cannon metal: brittle but cheap.")),
    q('eng_ca_creuset', 'eng_ca_fonte', 'n', bc('basin_foundry_lid'), ("Le creuset", "Foundry Lid"),
      ("Posé sur un bassin **chauffé**, il fait fondre fonte, bronze ou acier en métal liquide à pomper vers les moules.",
       "On a **heated** basin, it melts iron, bronze or steel into liquid metal to pump to the casts.")),
    q('eng_ca_moules', 'eng_ca_atelier', 'p', [bc('very_small_cast_mould'), bc('medium_cast_mould'), bc('cannon_end_cast_mould'), bc('sliding_breech_cast_mould')], ("Les moules", "Cast Moulds"),
      ("Découpés à la scie. Chacun donne une forme : le petit pour le fût, le moyen pour la chambre, puis la culasse et le fond.",
       "Cut on the saw. Each gives a shape: small for the barrel, medium for the chamber, then breech and end.")),
    q('eng_ca_sable', 'eng_ca_moules', 'p', bc('casting_sand', 16), ("Le sable de coulée", "Casting Sand"),
      ("Il entoure les moules et forme le creux où couler le métal.", "It surrounds the moulds and forms the cavity for the metal.")),
    q('eng_ca_coulee', 'eng_ca_sable eng_ca_creuset', 'g', bc('cast_iron_cannon_end'), ("La première coulée", "First Casting"),
      ("Monte le moule couche par couche, verse la fonte liquide et attends que ça prenne : un comparateur indique le remplissage. Le **fond de canon** sort prêt à l'emploi.",
       "Build the cast layer by layer, pour molten iron and wait: a comparator shows fill level. The **cannon end** comes out ready.")),
    q('eng_ca_foreuse', 'eng_ca_atelier', 'n', [c('mechanical_bearing'), bc('cannon_drill'), bc('cannon_builder')], ("Forer et assembler", "Drill and Builder"),
      ("Fûts et chambres sortent pleins de la coulée. La foreuse, arrosée d'eau, les évide pendant qu'ils tournent sur un palier, à la même vitesse qu'elle.",
       "Barrels and chambers are cast solid. The drill, fed with water, bores them while they spin on a bearing at the same speed.")),
    q('eng_ca_tubes', 'eng_ca_coulee eng_ca_foreuse', 'g', [bc('cast_iron_cannon_chamber'), bc('cast_iron_cannon_barrel', 2)], ("Chambre et fût", "Chamber and Barrel"),
      ("Coule-les, fore-les, puis aligne : fond, chambre, fûts. Plus le canon est long, plus le tir porte.",
       "Cast, bore, then line up: end, chamber, barrels. The longer the gun, the farther it shoots.")),
    q('eng_ca_affut', 'eng_ca_foreuse', 'n', bc('cannon_mount'), ("L'affût", "Cannon Mount"),
      ("Le canon ne tire qu'assemblé sur un affût : un signal de redstone l'assemble, la rotation le pointe en hauteur et en azimut.",
       "A cannon only fires once assembled on a mount: redstone assembles it, rotation aims it.")),
    q('eng_ca_poudre', 'eng_ca_atelier', 'n', [bc('packed_gunpowder', 4), bc('powder_charge', 4)], ("La poudre", "Powder Charges"),
      ("La poudre à canon tassée à la presse devient une gargousse. Ne la noie pas : humide, elle part mal.",
       "Gunpowder pressed tight becomes a charge. Keep it dry: damp powder fails.")),
    q('eng_ca_boulet', 'eng_ca_poudre', 'p', [c('mechanical_crafter', 3), bc('solid_shot', 4)], ("Le boulet plein", "Solid Shot"),
      ("Le projectile de base, pour ouvrir les murs. Monte des crafteurs mécaniques pour les obus qui suivent.", "The basic projectile, for breaking walls. Set up mechanical crafters for the shells to come.")),
    q('eng_ca_charger', 'eng_ca_affut eng_ca_boulet', 'p', [bc('ram_rod'), bc('worm')], ("Charger le canon", "Loading"),
      ("La charge d'abord, le projectile ensuite : le refouloir les pousse, le tire-bourre les retire.",
       "Charge first, shell second: the ram rod pushes them in, the worm pulls them out.")),
    q('eng_ca_tir', 'eng_ca_charger eng_ca_tubes', 'f', bc('cast_iron_sliding_breech'), ("La culasse coulissante", "Sliding Breech"),
      ("Coulée, forée puis complétée avec son bloc de culasse : elle se charge par l'arrière. Le canon des forteresses est né.",
       "Cast, bored, then fitted with its breechblock: load from the rear. The fortress gun is born.")),
    q('eng_ca_obus', 'eng_ca_boulet', 'n', bc('he_shell', 2), ("L'obus explosif", "HE Shell"),
      ("Assemblé aux crafteurs mécaniques ; sans fusée il n'explose pas.", "Built on mechanical crafters; without a fuze it will not explode.")),
    q('eng_ca_fusee', 'eng_ca_obus', 'p', [bc('impact_fuze', 2), bc('timed_fuze', 2)], ("Les fusées", "Fuzes"),
      ("À impact : explose au choc, vissée à l'avant. Chronométrée : explose après le délai choisi.",
       "Impact: bursts on contact, fitted at the front. Timed: bursts after a set delay.")),
    q('eng_ca_bronze', 'eng_ca_creuset', 'n', bc('bronze_ingot', 16), ("Le bronze", "Bronze"),
      ("Cuivre et zinc avec un peu de poussière de braise, dans un bassin chauffé. Plus tenace que la fonte : il encaisse de plus grosses charges.",
       "Copper and zinc with some cinder flour in a heated basin. Tougher than cast iron: it takes bigger charges.")),
    q('eng_ca_acier', 'eng_ca_bronze', 'g', bc('steel_ingot', 16), ("L'acier", "Steel"),
      ("Deux fers et du charbon au mixeur chauffé. Il mène aux canons **frettés**, les plus solides avec le nethersteel.",
       "Two iron and coal in a heated mixer. It leads to **built-up** cannons, the strongest along with nethersteel.")),
]

# --------------------------------------------------------------------------------------------------------------
RADAR = [
    q('eng_ra_entree', '', 'p', [c('mechanical_press'), c('mechanical_mixer'), c('basin'), c('blaze_burner')], ("La défense", "Air Defence"),
      ("Des autocanons rapides et des **radars** qui les pointent tout seuls. Il te faut d'abord la chaîne du laiton.",
       "Fast autocannons and **radars** that aim them on their own. The brass chain comes first.")),
    q('eng_ra_atelier', 'eng_ra_entree', 'p', [c('mechanical_saw'), c('deployer')], ("Scie et déployeur", "Saw and Deployer"),
      ("La **scie** taille moules et antennes, le **déployeur** remplit les douilles et monte les écrans.",
       "The **saw** cuts moulds and antennas, the **deployer** fills cartridges and builds screens.")),
    q('eng_ra_fonte', 'eng_ra_atelier', 'n', [bc('cast_iron_autocannon_barrel'), bc('cast_iron_autocannon_breech')], ("Les pièces d'autocanon", "Autocannon Parts"),
      ("Mêmes gestes que pour le gros canon : moules d'autocanon, coulée de fonte, forage. La culasse se complète ensuite à la main ou au déployeur.",
       "Same steps as the big gun: autocannon moulds, cast iron, boring. The breech is then completed by hand or deployer.")),
    q('eng_ra_ressort', 'eng_ra_fonte', 'p', bc('cast_iron_autocannon_recoil_spring'), ("Le ressort de recul", "Recoil Spring"),
      ("Il fait reculer le canon au tir. La clé change la bouche et ajoute des poignées pour viser toi-même.",
       "It makes the barrel recoil. A wrench changes the muzzle and adds handles for manual aiming.")),
    q('eng_ra_affut', 'eng_ra_atelier', 'p', bc('cannon_mount'), ("L'affût de tourelle", "Turret Mount"),
      ("Le même affût que les gros canons. Sous lui viendront les contrôleurs automatiques.",
       "The same mount as big cannons. The automatic controllers go beneath it.")),
    q('eng_ra_munitions', 'eng_ra_fonte', 'n', bc('filled_autocannon_cartridge', 8), ("Les douilles", "Cartridges"),
      ("Une feuille découpée à la scie, pressée six fois, puis remplie de poudre au déployeur : une chaîne de munitions à monter.",
       "A sheet cut on the saw, pressed six times, then filled with powder by a deployer: an ammo line to build.")),
    q('eng_ra_chargeur', 'eng_ra_munitions', 'p', bc('autocannon_ammo_container'), ("Le chargeur", "Ammo Container"),
      ("Il range les cartouches et se clipse sur la culasse. Un bras mécanique peut le remplacer tout seul.",
       "It holds rounds and clips onto the breech. A mechanical arm can swap it for you.")),
    q('eng_ra_radar', 'eng_ra_atelier', 'g', [rd('radar_bearing'), rd('radar_receiver_block'), rd('radar_dish_block', 2), rd('radar_plate_block', 4)], ("L'antenne radar", "Radar Dish"),
      ("Colle parabole, plaques et récepteur sur le palier radar : l'antenne tourne et balaie le ciel.",
       "Glue dish, plates and receiver onto the radar bearing: the antenna sweeps the sky.")),
    q('eng_ra_ecran', 'eng_ra_radar', 'n', [rd('monitor'), rd('data_link', 2)], ("L'écran de contrôle", "Radar Monitor"),
      ("Relie radar et moniteur avec des **liaisons de données** : tout ce qui approche s'affiche.",
       "Link radar and monitor with **data links**: anything approaching shows up.")),
    q('eng_ra_reseau', 'eng_ra_ecran', 'g', [rd('network_filterer'), rd('target_filter_item'), rd('radar_filter_item')], ("Le cerveau du réseau", "Network Core"),
      ("Le **contrôleur de réseau** réunit radar et armes. Les filtres excluent les cibles à épargner et activent le tir automatique.",
       "The **network controller** joins radar and guns. Filters exclude friendly targets and enable auto targeting.")),
    q('eng_ra_tourelle', 'eng_ra_reseau eng_ra_affut', 'f', [rd('auto_yaw_controller'), rd('auto_pitch_controller'), rd('fire_controller')], ("La tourelle autonome", "Auto Turret"),
      ("Contrôleur d'azimut sous l'affût, contrôleur de site et de feu à côté, tous reliés au réseau : ta base se défend seule.",
       "Yaw controller under the mount, pitch and fire controllers beside it, all linked: your base defends itself.")),
    q('eng_ra_jumelles', 'eng_ra_reseau', 'p', rd('binoculars'), ("Les jumelles", "Binoculars"),
      ("Appaire-les au contrôleur (accroupi + clic), zoome et maintiens le clic gauche : les canons suivent ton regard.",
       "Pair them with the controller (sneak-click), zoom and hold left click: the guns follow your aim.")),
    q('eng_ra_guidee', 'eng_ra_radar', 'n', rd('guided_fuze'), ("La fusée guidée", "Guided Fuze"),
      ("Un récepteur radar dans l'obus, pour les tirs qui ne ratent pas.", "A radar receiver in the shell, for shots that find their mark.")),
]

# --------------------------------------------------------------------------------------------------------------
RESEAU = [
    q('eng_re_entree', '', 'p', [c('mechanical_press'), c('mechanical_mixer'), c('basin'), c('blaze_burner'), ca('copper_wire', 8)], ("Le réseau électrique", "Power Grid"),
      ("**Advanced Electricity** : lampes, disjoncteurs, pylônes et énergie du vent et du soleil. Le fil de cuivre du laminoir est ta matière première, le mixeur chauffé fera le verre des ampoules.",
       "**Advanced Electricity**: lamps, breakers, pylons, wind and solar. The rolling mill's copper wire is your raw material; the heated mixer makes bulb parts.")),
    q('eng_re_outils', 'eng_re_entree', 'p', [lb('screwdriver'), lb('cable_clip', 8)], ("L'électricien", "Electrician Kit"),
      ("Le tournevis règle les appareils, les attaches fixent les câbles proprement.",
       "The screwdriver configures devices, clips fix cables neatly.")),
    q('eng_re_compteur', 'eng_re_outils', 'p', [c('electron_tube', 1), lb('power_meter'), lb('fuse_box')], ("Le tableau", "Fuse Box"),
      ("La boîte à fusibles partage le courant en **4 circuits**, reliés à la bobine de câble ; le compteur mesure ce qui passe et garde l'historique.",
       "The fuse box splits power into **4 circuits**, wired with a spool; the meter measures the flow and keeps a history.")),
    q('eng_re_disjoncteur', 'eng_re_compteur', 'n', [lb('fuse_16a', 4), lb('breaker_16a', 2)], ("Fusibles et coupures", "Fuses and Breakers"),
      ("Une surcharge grille le fusible ; le disjoncteur se réenclenche au levier. Un fusible grillé se répare avec du fil.",
       "An overload blows the fuse; a breaker resets. A burnt fuse is rebuilt with wire.")),
    q('eng_re_secours', 'eng_re_disjoncteur', 'p', [lb('emergency_stop'), lb('transfer_switch')], ("Sécurité", "Safety Gear"),
      ("L'arrêt d'urgence coupe tout, l'inverseur de source bascule sur la réserve.", "The emergency stop cuts all, the transfer switch falls back to reserve.")),
    q('eng_re_solaire', 'eng_re_outils', 'n', lb('solar_panel', 4), ("Le soleil", "Solar Panels"),
      ("De petits panneaux sans carburant ; ils s'agrandissent en modèles moyens puis larges.",
       "Small fuel-free panels; upgradeable to medium and large.")),
    q('eng_re_eolienne', 'eng_re_outils', 'n', [c('propeller', 1), lb('wind_turbine_small', 2)], ("L'éolienne", "Wind Turbine"),
      ("Une hélice, un arbre et une tôle : le vent produit à toute heure.", "A propeller, shaft and sheet: wind works day and night.")),
    q('eng_re_batterie', 'eng_re_solaire', 'p', lb('low_voltage_battery', 2), ("La batterie", "Battery"),
      ("Elle passe la nuit quand les panneaux dorment.", "It carries you through the night while panels sleep.")),
    q('eng_re_grande', 'eng_re_eolienne', 'g', lb('wind_turbine_large'), ("La grande éolienne", "Large Turbine"),
      ("Petite, moyenne (avec un arbre de plus), puis grande (avec un bloc de fer). Plus elle est haute et dégagée, plus elle produit ; l'orage l'accélère.",
       "Small, medium (one more shaft), then large (an iron block). The higher and freer it stands, the more it makes; storms speed it up.")),
    q('eng_re_pylones', 'eng_re_compteur', 'n', [lb('pylon_foot'), lb('pylon_segment', 4), lb('pylon_top'), lb('pylon_arm', 2)], ("Les pylônes", "HV Pylons"),
      ("Pied, segments, tête et bras : des lignes hautes tension qui traversent les Comptoirs.",
       "Foot, segments, top and arms: high-voltage lines across the land.")),
    q('eng_re_transfo', 'eng_re_pylones', 'g', lb('transformer'), ("Le transformateur", "Transformer"),
      ("Il relie la haute tension des pylônes au réseau basse tension de ta maison, avec un peu de perte.",
       "It links the pylons' high voltage to your home's low voltage grid, with a small loss.")),
    q('eng_re_lampes', 'eng_re_outils', 'p', [lb('light_bulb', 4), lb('industrial_lamp', 2), lb('light_switch', 2)], ("Que la lumière soit", "Lighting"),
      ("Ampoules, lampes industrielles et interrupteurs : l'atelier ne dort plus.", "Bulbs, industrial lamps and switches: the workshop never sleeps.")),
    q('eng_re_ville', 'eng_re_lampes', 'p', [lb('street_lamp', 2), lb('traffic_light')], ("La voirie", "Street Works"),
      ("Lampadaires et feux pour les routes de tes quartiers.", "Street lamps and traffic lights for your roads.")),
    q('eng_re_cloture', 'eng_re_disjoncteur', 'n', [lb('electric_fence', 8), lb('fence_energizer')], ("La clôture", "Electric Fence"),
      ("Un électrificateur et des fils de fer : les monstres réfléchiront avant d'approcher.", "An energizer and iron wire: monsters think twice.")),
]

# --------------------------------------------------------------------------------------------------------------
MTR = [
    q('eng_mt_entree', '', 'p', mtr('brush'), ("Le métro", "Metro Lines"),
      ("**Minecraft Transit Railway** : métros, bateaux, téléphériques et avions sur des lignes que tu traces. Un pinceau sert à peaufiner les blocs.",
       "**Minecraft Transit Railway**: metros, ferries, cable cars and planes on lines you draw. The brush fine-tunes blocks.")),
    q('eng_mt_noeud', 'eng_mt_entree', 'n', mtr('rail', 8), ("Les nœuds de rail", "Rail Nodes"),
      ("Pose des nœuds, puis relie-les deux à deux avec un connecteur : le mod calcule la courbe.",
       "Place nodes, then join pairs with a connector: the mod draws the curve.")),
    q('eng_mt_connecteur', 'eng_mt_noeud', 'p', [mtr('rail_connector_20', 4), mtr('rail_connector_80', 4)], ("Les voies", "Rail Connectors"),
      ("Le matériau fixe la vitesse maximale : bois 20, pierre 40, fer 80 km/h et au-delà jusqu'à 300 en diamant.",
       "The material sets top speed: wood 20, stone 40, iron 80 km/h and up to 300 with diamond.")),
    q('eng_mt_quai', 'eng_mt_connecteur', 'n', [mtr('rail_connector_platform', 2), mtr('rail_connector_siding', 2), mtr('rail_connector_turn_back', 2)], ("Quais et garages", "Platforms and Sidings"),
      ("La voie de **quai** est l'arrêt, la voie de **garage** loge le train, le rebroussement le fait repartir.",
       "**Platform** rails are stops, **siding** rails park trains, turn-back rails reverse them.")),
    q('eng_mt_tableau', 'eng_mt_quai', 'g', mtr('dashboard'), ("Le poste central", "Railway Dashboard"),
      ("Le tableau de bord ferroviaire : tu y dessines les stations et les lignes, puis le dépôt qui lance les rames.",
       "The railway dashboard: draw stations and routes, then the depot that dispatches trains.")),
    q('eng_mt_clef', 'eng_mt_tableau', 'n', mtr('driver_key_dispenser'), ("Les clefs de conduite", "Driver Keys"),
      ("Le distributeur remet des clefs qui autorisent à conduire ou à ouvrir les portes.",
       "The dispenser hands out keys allowing driving or door control.")),
    q('eng_mt_billet', 'eng_mt_tableau', 'n', [mtr('ticket_machine'), mtr('ticket_barrier_entrance_1'), mtr('ticket_barrier_exit_1')], ("La billetterie", "Ticketing"),
      ("Machine à billets et portillons : le métro devient un commerce comme les Comptoirs.",
       "Ticket machine and barriers: the metro becomes a trade like any counter.")),
    q('eng_mt_info', 'eng_mt_tableau', 'p', [mtr('pids_1', 2), mtr('arrival_projector_1_small', 2), mtr('clock')], ("Les voyageurs", "Passenger Info"),
      ("Panneaux d'arrivée, projecteurs et horloge de quai.", "Arrival boards, projectors and a platform clock.")),
    q('eng_mt_signaux', 'eng_mt_connecteur', 'n', [mtr('signal_light_1', 2), mtr('signal_connector_red', 2)], ("La signalisation", "Signalling"),
      ("Les connecteurs de signal découpent la voie en cantons colorés ; les feux les affichent.",
       "Signal connectors split track into coloured blocks; lights display them.")),
    q('eng_mt_ascenseur', 'eng_mt_entree', 'n', [mtr('lift_track_1', 8), mtr('lift_door_1'), mtr('lift_buttons_1', 2), mtr('escalator', 2)], ("Monter et descendre", "Lifts"),
      ("Rails d'ascenseur, portes et boutons d'appel, ou des escaliers mécaniques pour les correspondances.",
       "Lift tracks, doors and call buttons, or escalators for transfers.")),
    q('eng_mt_portes', 'eng_mt_quai', 'p', [mtr('psd_door', 2), mtr('psd_glass', 2)], ("Les portes palières", "Platform Doors"),
      ("Elles s'ouvrent avec le train à quai.", "They open with the train at the platform.")),
    q('eng_mt_autres', 'eng_mt_tableau', 'p', [mtr('dashboard_2'), mtr('boat_node', 4), mtr('rail_connector_cable_car', 2)], ("Bateaux et cabines", "Ferries and Cabins"),
      ("Même principe sur l'eau (nœuds et tableau bateau) et dans les airs (téléphérique).",
       "Same idea on water (boat nodes and dashboard) and in the air (cable car).")),
    q('eng_mt_station', 'eng_mt_billet eng_mt_info', 'f', ('item', 'jsblock:fare_saver', 1), ("La gare complète", "Grand Station"),
      ("Avec le **Joban Client** : borne de réduction, comme dans les vraies gares. Ta station vaut une capitale.",
       "With the **Joban Client**: a fare saver, as in real stations. A station worthy of a capital.")),
]

# --------------------------------------------------------------------------------------------------------------
AUTO = [
    q('eng_au_entree', '', 'p', car('screw_driver'), ("L'atelier automobile", "Car Workshop"),
      ("Le mod **Car** : une voiture que tu assembles pièce par pièce et nourris en biodiesel de colza. Premiers outils.",
       "The **Car** mod: a vehicle you assemble part by part and fuel with canola biodiesel. First tools.")),
    q('eng_au_kit', 'eng_au_entree', 'p', [car('wrench'), car('hammer'), car('repair_kit')], ("La boîte à outils", "Toolbox"),
      ("Le kit de réparation ne répare qu'une voiture très abîmée (plus de 90 %) : de quoi rentrer à l'atelier.",
       "The repair kit only works above 90% damage: enough to limp to the workshop.")),
    q('eng_au_atelier', 'eng_au_kit', 'g', [car('car_workshop'), car('car_workshop_outter', 8)], ("Le pont d'atelier", "Workshop Floor"),
      ("Un bloc central et huit pièces autour, en carré de 3 × 3. C'est là qu'on assemble et répare les voitures.",
       "One centre block ringed by eight parts in a 3x3. Cars are built and repaired here.")),
    q('eng_au_roues', 'eng_au_entree', 'p', car('wheel', 4), ("Les roues", "Wheels"),
      ("Laine noire et fer ; certaines carrosseries veulent de grandes roues.", "Black wool and iron; some bodies want big wheels.")),
    q('eng_au_moteur', 'eng_au_entree', 'n', [car('engine_piston', 3), car('engine_3_cylinder')], ("Le moteur", "Engine"),
      ("Pistons, silex et blocs de fer : un trois-cylindres. Deux d'entre eux donnent un six-cylindres.",
       "Pistons, flint and iron blocks: a three-cylinder. Two make a six.")),
    q('eng_au_reservoir', 'eng_au_entree', 'p', [car('tank', 1), car('small_tank')], ("Le réservoir", "Fuel Tank"),
      ("Sans réservoir, pas de départ.", "No tank, no trip.")),
    q('eng_au_voiture', 'eng_au_atelier eng_au_roues eng_au_moteur eng_au_reservoir', 'g', car('oak_body'), ("La carrosserie", "Car Body"),
      ("Carrosserie en bois, roues, moteur et réservoir dans l'atelier : ta première voiture. Des modèles en béton (berline, SUV, camion) existent en toutes couleurs.",
       "Wood body, wheels, engine and tank in the workshop: your first car. Concrete sports, SUV and truck bodies come in every colour.")),
    q('eng_au_generateur', 'eng_au_moteur', 'n', [car('crank'), car('dynamo')], ("La dynamo", "Dynamo"),
      ("Manivelle posée sur la dynamo : de l'énergie à la main pour lancer les premières machines.",
       "Crank on top of the dynamo: hand power to start the first machines.")),
    q('eng_au_methanol', 'eng_au_generateur', 'n', car('blastfurnace'), ("Le méthanol", "Methanol"),
      ("Ce haut fourneau cuit les bûches : charbon de bois et **méthanol**.", "This furnace cooks logs into charcoal and **methanol**.")),
    q('eng_au_colza', 'eng_au_generateur', 'n', [car('oilmill'), car('canola', 16)], ("Le colza", "Canola"),
      ("Les graines tombent parfois des hautes herbes. Cultive le colza, puis presse-le au **moulin à huile**.",
       "Seeds drop now and then from tall grass. Grow canola, then press it in the **oil mill**.")),
    q('eng_au_carburant', 'eng_au_methanol eng_au_colza', 'g', [car('backmix_reactor'), car('split_tank')], ("La raffinerie", "Refinery"),
      ("Le réacteur mêle huile de colza et méthanol ; la cuve de séparation rend le **biodiesel** et la glycérine.",
       "The reactor blends canola oil and methanol; the split tank yields **biodiesel** and glycerin.")),
    q('eng_au_generatrice', 'eng_au_carburant', 'p', car('generator'), ("Le groupe", "Generator"),
      ("Au biodiesel, il alimente toute la raffinerie.", "On biodiesel it powers the whole refinery.")),
    q('eng_au_station', 'eng_au_carburant eng_au_voiture', 'f', [car('gas_station'), car('canister')], ("La station-service", "Fuel Station"),
      ("Gare la voiture devant et fais le plein. Accroupi avec le jerrican, tu emportes une réserve. Tu peux même fixer un prix.",
       "Park in front and fill up. Sneak-click with a canister to carry spare fuel. You can even set a price.")),
    q('eng_au_conteneur', 'eng_au_voiture', 'p', [car('white_transporter_body'), car('white_container')], ("Le camion", "Truck"),
      ("La carrosserie de transport porte un conteneur (coffre) ou une citerne.", "The transporter body carries a container or a tank.")),
    q('eng_au_route', 'eng_au_voiture', 'p', [car('asphalt', 32), car('painter')], ("La route", "Roads"),
      ("Asphalte et pinceau à lignes : flèches, zébras et places de parking.", "Asphalt and a line painter: arrows, crossings and parking bays.")),
]

# --------------------------------------------------------------------------------------------------------------
MTS = [
    q('eng_vi_manuel', '', 'p', mts('handbook_car'), ("Le manuel", "Read the Manual"),
      ("**Immersive Vehicles** : voitures, avions et hélicos détaillés, montés aux établis. Lis le manuel avant tout.",
       "**Immersive Vehicles**: detailed cars, planes and helicopters built at benches. Read the manual first.")),
    q('eng_vi_outils', 'eng_vi_manuel', 'p', [mts('wrench'), mts('screwdriver'), mts('key')], ("Clés et outils", "Tools"),
      ("La clé à molette démonte et règle, la clé de contact protège ton engin.", "The wrench works on parts, the key locks your ride.")),
    q('eng_vi_etabli', 'eng_vi_outils', 'g', mts('vehiclebench'), ("L'établi véhicule", "Vehicle Bench"),
      ("Il fabrique les châssis de tous les packs. La liste des matériaux s'affiche dans l'établi.",
       "It builds the chassis of every pack. Materials are listed in the bench.")),
    q('eng_vi_pieces', 'eng_vi_outils', 'n', [op('plating', 16), op('screws', 32)], ("Tôles et vis", "Sheets and Screws"),
      ("Les matières premières des véhicules du pack officiel ; s'ajoutent tubes, ressorts et fils.",
       "Raw parts for the official pack vehicles, along with tubes, springs and wire.")),
    q('eng_vi_moteurbench', 'eng_vi_pieces', 'n', mts('enginebench'), ("L'établi moteur", "Engine Bench"),
      ("Les moteurs sortent d'ici : essence, diesel ou aviation, chacun son carburant.", "Engines are built here: gasoline, diesel or avgas.")),
    q('eng_vi_roues', 'eng_vi_pieces', 'p', [mts('wheelbench'), mts('seatbench')], ("Roues et sièges", "Wheels and Seats"),
      ("Les établis des roues et des sièges.", "Benches for wheels and seats.")),
    q('eng_vi_moteur', 'eng_vi_moteurbench', 'n', op('engineamci4'), ("Un quatre-cylindres", "Four-Cylinder"),
      ("L'AMC I4 : un moteur de voiture accessible. Place-le sur le châssis posé au sol.",
       "The AMC I4: an approachable car engine. Fit it onto a placed chassis.")),
    q('eng_vi_voiture', 'eng_vi_etabli eng_vi_moteur eng_vi_roues', 'f', op('wheelsmall', 4), ("La monter", "Assemble It"),
      ("Châssis, moteur, sièges et quatre roues : il est temps de rouler. Les autres packs (CMA, IAV, UNU) ajoutent camions, blindés et avions.",
       "Chassis, engine, seats and four wheels: time to drive. Other packs (CMA, IAV, UNU) add trucks, armour and aircraft.")),
    q('eng_vi_carburant', 'eng_vi_moteurbench', 'n', [mts('fuelpump'), mts('jerrycan')], ("Faire le plein", "Refuelling"),
      ("Pompe et jerrican. Les moteurs acceptent le diesel, le biodiesel, l'essence et l'éthanol de **Diesel Generators**, ou la lave.",
       "Pump and jerrycan. Engines take **Diesel Generators** diesel, biodiesel, gasoline and ethanol, or lava.")),
    q('eng_vi_electrique', 'eng_vi_carburant', 'p', [mts('charger'), mts('jumperpack')], ("La batterie", "Batteries"),
      ("Chargeur pour l'électrique, booster pour la panne.", "A charger for electrics, a jump pack for flat batteries.")),
    q('eng_vi_avion', 'eng_vi_etabli eng_vi_moteurbench', 'n', [mts('propellerbench'), op('propellersmall2blade')], ("Décoller", "Take Off"),
      ("L'établi des hélices. Le manuel de vol explique la suite : les avions se pilotent vraiment.",
       "The propeller bench. The flight manual explains the rest: planes really fly.")),
    q('eng_vi_peinture', 'eng_vi_etabli', 'p', [mts('paintgun'), mts('partscanner'), mts('decorbench')], ("La finition", "Finishing"),
      ("Pistolet à peinture, scanner de pièces et établi décoratif.", "Paint gun, part scanner and decor bench.")),
]

# --------------------------------------------------------------------------------------------------------------
FRET = [
    q('eng_fr_chaine', '', 'p', ll('spring', 6), ("La chaîne d'attelage", "Vehicle Chain"),
      ("**Little Logistics** : péniches et petits trains qui transportent seuls. La chaîne relie les wagons : clic sur l'un puis sur l'autre.",
       "**Little Logistics**: barges and small trains that haul on their own. The chain links vehicles: click one, then the next.")),
    q('eng_fr_remorqueur', 'eng_fr_chaine', 'g', ll('tug'), ("Le remorqueur", "Steam Tug"),
      ("Un four, du fer et des pistons. Il brûle n'importe quel combustible de four et tire toutes les péniches.",
       "A furnace, iron and pistons. It burns any furnace fuel and tows every barge.")),
    q('eng_fr_peniche', 'eng_fr_remorqueur', 'p', [ll('barge', 2), ll('barrel_barge')], ("Les péniches", "Barges"),
      ("La péniche-coffre et la péniche-tonneau portent tes cargaisons.", "Chest and barrel barges carry your cargo.")),
    q('eng_fr_route', 'eng_fr_remorqueur', 'n', [ll('transmitter_component', 1), ll('tug_route')], ("La route", "Tug Route"),
      ("Clic droit aux points de passage, puis range l'objet dans le remorqueur : il suit les nœuds dans l'ordre.",
       "Right-click waypoints, then slot it into the tug: it follows nodes in order.")),
    q('eng_fr_quais', 'eng_fr_peniche eng_fr_route', 'n', [ll('tug_dock'), ll('barge_dock', 2)], ("Les quais", "Docks"),
      ("Aligne le quai du remorqueur et ceux des péniches : des entonnoirs chargent et déchargent sans toi.",
       "Line up tug and barge docks: hoppers load and unload without you.")),
    q('eng_fr_guides', 'eng_fr_route', 'p', [ll('guide_rail_tug', 4), ll('guide_rail_corner', 2), ll('vessel_detector')], ("Les virages", "Guide Rails"),
      ("Sous l'eau, ils forcent la trajectoire dans les passages étroits ; le détecteur émet un signal au passage.",
       "Underwater, they force the path through tight spots; the detector signals passing boats.")),
    q('eng_fr_peche', 'eng_fr_quais', 'n', [ll('fishing_barge'), ll('vacuum_barge')], ("Pêche et ramassage", "Fishing and Sweeping"),
      ("La péniche de pêche lance en pleine mer, la ramasseuse avale les objets : attelle une péniche-coffre derrière.",
       "The fishing barge casts at sea, the collector sweeps items: hitch a chest barge behind.")),
    q('eng_fr_fluide', 'eng_fr_quais', 'p', [ll('fluid_barge'), ll('fluid_hopper'), ll('rapid_hopper')], ("Les liquides", "Fluid Cargo"),
      ("La péniche-citerne et son entonnoir à fluides : pétrole et lave voyagent par les canaux.",
       "Tank barge and fluid hopper: oil and lava travel by canal.")),
    q('eng_fr_electrique', 'eng_fr_route', 'n', [ll('energy_tug'), ll('vessel_charger')], ("Remorqueur à courant", "Energy Tug"),
      ("Rechargé à quai par un chargeur relié à ton réseau FE.", "Recharged at dock by a charger wired to your FE grid.")),
    q('eng_fr_wagons', 'eng_fr_chaine', 'n', [ll('seater_car'), ll('chest_car', 2)], ("Les wagonnets", "Train Cars"),
      ("La version sur rails vanilla : un wagon passager, des wagons-coffres.", "The vanilla rail version: a passenger car and chest cars.")),
    q('eng_fr_locomotive', 'eng_fr_wagons', 'g', ll('steam_locomotive'), ("La locomotive", "Steam Locomotive"),
      ("Wagon, four et pistons. Elle brûle du combustible, chargé par entonnoirs à côté des rails de quai.",
       "Car, furnace and pistons. It burns fuel, fed by hoppers beside docking rails.")),
    q('eng_fr_aiguillage', 'eng_fr_locomotive', 'n', [ll('transmitter_component', 2), ll('locomotive_route'), ll('automatic_switch_rail', 2)], ("Les aiguillages", "Auto Switches"),
      ("La feuille de route et les aiguillages automatiques choisissent la bifurcation vers la destination la plus proche.",
       "The route item and auto switches pick the branch toward the nearest stop.")),
    q('eng_fr_ligne', 'eng_fr_aiguillage', 'f', [ll('locomotive_dock_rail'), ll('car_dock_rail', 2), ll('conductors_wrench')], ("La ligne complète", "Full Line"),
      ("Rails de quai alignés, locomotive en tête : la marchandise circule seule. La clé du chef de train suit tes engins enregistrés.",
       "Docking rails in line, engine first: goods flow alone. The conductor's wrench tracks registered vehicles.")),
]

# --------------------------------------------------------------------------------------------------------------
ARMES = [
    q('eng_ar_table', '', 'n', tz('gun_smith_table'), ("L'armurier", "Gun Smith Table"),
      ("**TaCZ** : les armes à feu. Bûches, fer et bloc de fer donnent l'établi d'armurier, d'où sortent fusils et pistolets.",
       "**TaCZ**: firearms. Logs, iron and an iron block make the gun smith table, source of rifles and pistols.")),
    q('eng_ar_arme', 'eng_ar_table', 'g', tz('modern_kinetic_gun'), ("La première arme", "First Gun"),
      ("Choisis un modèle à l'établi. Fer et cuivre pour les pistolets, bien plus pour les fusils d'assaut.",
       "Pick a model at the table. Iron and copper for pistols, far more for rifles.")),
    q('eng_ar_caisse', 'eng_ar_table', 'p', tz('ammo_box'), ("La boîte à munitions", "Ammo Box"),
      ("Elle nourrit l'arme au rechargement ; il en existe en fer, en or et en diamant.", "It feeds reloads; iron, gold and diamond tiers exist.")),
    q('eng_ar_munitions', 'eng_ar_caisse', 'p', [tz('workbench_a'), tz('ammo', 64)], ("L'atelier à munitions", "Ammo Bench"),
      ("Un établi dédié aux cartouches. Cuivre et poudre : vérifie le calibre de ton arme.",
       "A bench for cartridges. Copper and gunpowder: check your gun's calibre.")),
    q('eng_ar_accessoires', 'eng_ar_arme', 'n', [tz('workbench_c'), tz('attachment')], ("Les accessoires", "Attachments"),
      ("Lunettes, silencieux, poignées : montés à la table des accessoires.", "Scopes, suppressors, grips: fitted at the attachment table.")),
    q('eng_ar_cible', 'eng_ar_arme', 'p', [tz('target'), tz('target_minecart')], ("Le stand de tir", "Firing Range"),
      ("Cibles fixes et mobiles pour régler ta visée avant le vrai combat.", "Still and moving targets to zero your aim.")),
    q('eng_ar_vitrine', 'eng_ar_arme', 'p', [tz('gun_display_case'), tz('gun_pegboard')], ("La vitrine", "Display Case"),
      ("Expose ta collection.", "Show off your collection.")),
    q('eng_ar_tourelle', 'eng_ar_arme', 'n', tt('scrap_turret'), ("La tourelle de fortune", "Scrap Turret"),
      ("**TaCZ Turrets** : à l'établi des tourelles (barreaux, fer, établi), assemble une base puis donne-lui une arme et des munitions.",
       "**TaCZ Turrets**: at the turret workbench (iron bars, iron, crafting table), build a base, then give it a gun and ammo.")),
    q('eng_ar_industrielle', 'eng_ar_tourelle', 'n', [c('mechanical_press'), c('mechanical_mixer'), c('basin'), c('blaze_burner'), tt('industrial_turret')], ("Tourelle industrielle", "Industrial Turret"),
      ("Plus résistante : fer, cuivre et obsidienne. Prépare aussi presse, mixeur, bassin et brûleur pour le laiton.", "Sturdier: iron, copper and obsidian. Ready press, mixer, basin and burner for brass.")),
    q('eng_ar_tactique', 'eng_ar_industrielle', 'n', tt('tactical_turret'), ("La tourelle tactique", "Tactical Turret"),
      ("Fer, or, lapis et diamants : une sentinelle sérieuse.", "Iron, gold, lapis and diamonds: a serious sentry.")),
    q('eng_ar_deployeur', 'eng_ar_industrielle', 'p', c('deployer'), ("Le déployeur", "Deployer"),
      ("Il réalise les mécanismes de précision exigés par la tourelle de laiton.", "It crafts the precision mechanisms the brass turret needs.")),
    q('eng_ar_laiton', 'eng_ar_deployeur', 'g', [c('precision_mechanism', 1), tt('brass_turret')], ("La tourelle de laiton", "Brass Turret"),
      ("Create et armes réunis : laiton, carters et mécanismes de précision.", "Create meets guns: brass, casings and precision mechanisms.")),
    q('eng_ar_laser', 'eng_ar_tourelle', 'p', tt('laser_designator'), ("Le désignateur", "Laser Designator"),
      ("Clic droit sur une tourelle pour la lier ; maintiens le clic gauche pour diriger le feu.",
       "Right-click a turret to link it; hold left click to direct fire.")),
    q('eng_ar_acier', 'eng_ar_tactique eng_ar_laiton', 'f', tt('steel_turret'), ("La tourelle d'acier", "Steel Turret"),
      ("Les plaques et composants d'**Immersive Engineering** font le rempart final. Les modes agressif ou économe règlent sa cadence.",
       "**Immersive Engineering** plates and parts make the final rampart. Aggressive or conservative modes set its fire rate.")),
]

# --------------------------------------------------------------------------------------------------------------
FORGE = [
    q('eng_fo_etabli', '', 'n', ma('workbench_block'), ("L'établi d'armes", "Arms Workbench"),
      ("**Mega's Arms** : des armes historiques à forger, avec garde, parade et saignement. Des bûches, des silex et un bâton.",
       "**Mega's Arms**: historical weapons with guard, parry and bleed. Logs, flint and a stick.")),
    q('eng_fo_marteau', 'eng_fo_etabli', 'p', [ma('wooden_smithing_hammer'), ma('handle', 2)], ("Marteau et poignée", "Hammer and Handle"),
      ("Forger demande un marteau du bon rang. La poignée (bâton et cuir) équipe les épées.",
       "Forging needs a hammer of the right tier. Handles (stick and leather) fit swords.")),
    q('eng_fo_bois', 'eng_fo_marteau', 'p', ma('wooden_arming_sword'), ("L'entraînement", "Practice Sword"),
      ("Les armes de bois se font à l'établi : apprends à parer en bloquant juste avant le coup.",
       "Wooden weapons are made at the workbench: learn to parry by blocking just before the hit.")),
    q('eng_fo_forge', 'eng_fo_marteau', 'g', [ma('forge_block'), ma('copper_smithing_hammer'), ma('iron_smithing_hammer')], ("La forge", "The Forge"),
      ("Four, bloc de fer, seau d'eau et ton établi. Le marteau de cuivre forge l'or, le marteau de fer forge le cuivre.",
       "Furnace, iron block, water bucket and your workbench. A copper hammer forges gold, an iron one forges copper.")),
    q('eng_fo_acier', 'eng_fo_forge', 'n', [ma('steel_charge', 4), ma('steel_ingot', 4)], ("L'acier", "Steel Charge"),
      ("Fer, charbon de bois et argile forment la charge d'acier, cuite au haut fourneau.",
       "Iron, charcoal and clay make a steel charge, cooked in a blast furnace.")),
    q('eng_fo_fer', 'eng_fo_acier', 'n', [ma('steel_smithing_hammer'), ma('iron_katana')], ("Le fer", "Iron Blades"),
      ("Avec le marteau d'acier, les armes de fer sortent de la forge : katana, hallebarde, rapière, au choix.",
       "With a steel hammer the forge turns out iron weapons: katana, halberd, rapier, your pick.")),
    q('eng_fo_armure', 'eng_fo_acier', 'n', [ma('steel_helmet'), ma('steel_chestplate'), ma('steel_leggings'), ma('steel_boots')], ("L'armure d'acier", "Steel Armour"),
      ("Casque, plastron, jambières et bottes en lingots d'acier : la parure du soldat des Comptoirs.", "Helmet, chestplate, leggings and boots from steel ingots: a soldier's full suit.")),
    q('eng_fo_nether', 'eng_fo_acier', 'g', [ma('nether_forge_block'), ma('diamond_smithing_hammer')], ("La forge du Nether", "Nether Forge"),
      ("Briques rouges, haut fourneau, bâton de Blaze, bloc d'acier et ta forge : seule elle travaille l'acier et la netherite.",
       "Red nether bricks, blast furnace, blaze rod, steel block and your forge: only it works steel and netherite.")),
    q('eng_fo_lame', 'eng_fo_nether', 'n', ma('steel_longsword'), ("L'épée longue", "Longsword"),
      ("Marteau de diamant, nuggets et lingots d'acier et une poignée. Chaque arme a sa portée et sa garde.",
       "Diamond hammer, steel nuggets and ingots, a handle. Each weapon has its reach and guard.")),
    q('eng_fo_maitre', 'eng_fo_lame', 'f', [ma('netherite_smithing_hammer'), ma('netherite_zweihander')], ("La lame du maître", "Master Blade"),
      ("Marteau de netherite à la table de forge, puis une épée à deux mains d'acier promue en netherite. L'œuvre d'une vie.",
       "Netherite hammer at the smithing table, then a steel zweihander upgraded to netherite. A life's work.")),
]

# --------------------------------------------------------------------------------------------------------------
SECURITE = [
    q('eng_se_entree', '', 'p', sc('laser_block', 2), ("La sécurité", "Security"),
      ("**SecurityCraft** : serrures, caméras et pièges qui ne reconnaissent que toi. Deux blocs laser face à face forment un faisceau d'alarme.",
       "**SecurityCraft**: locks, cameras and traps that only obey you. Two laser blocks facing each other form an alarm beam.")),
    q('eng_se_renforceur', 'eng_se_entree', 'g', sc('universal_block_reinforcer_lvl1'), ("Le renforceur", "Block Reinforcer"),
      ("Diamant, verre, bloc laser : il change pierre, fer, coffres et plus en versions **renforcées**, cassables par toi seul. Tout le reste en découle.",
       "Diamond, glass, laser block: it turns stone, iron and more into **reinforced** blocks only you can break. All else follows.")),
    q('eng_se_panneau', 'eng_se_renforceur', 'p', [sc('reinforced_stone', 16), sc('keypad_item')], ("Le panneau à code", "Key Panel"),
      ("Renforce de la pierre, fais-en un bouton, ajoute une plaque de pression lourde : le panneau de touches.",
       "Reinforce stone, make a button, add a heavy pressure plate: the key panel.")),
    q('eng_se_digicode', 'eng_se_panneau', 'n', [sc('keypad_frame'), sc('keypad')], ("Le digicode", "Keypad"),
      ("Pose un **cadre**, clic droit avec le panneau, choisis un code : la porte n'obéit qu'à lui.",
       "Place a **frame**, right-click with the panel, set a code: the door obeys only that.")),
    q('eng_se_coffre', 'eng_se_panneau', 'n', [sc('keypad_chest'), sc('briefcase')], ("Le coffre à code", "Locked Chest"),
      ("Un panneau sur un coffre posé ; la mallette, elle, garde 12 cases sous code et se transporte.",
       "A panel onto a placed chest; the briefcase keeps 12 locked slots on the go.")),
    q('eng_se_porte', 'eng_se_digicode', 'p', [sc('door_indestructible_iron_item'), sc('keypad_door_item')], ("La porte blindée", "Armoured Door"),
      ("Porte renforcée, puis porte à digicode : la première barrière.", "A reinforced door, then a keypad door.")),
    q('eng_se_cartes', 'eng_se_renforceur', 'n', [sc('keycard_reader'), sc('keycard_lv1', 2), sc('keycard_holder')], ("Les cartes d'accès", "Keycards"),
      ("Lecteur et cartes à cinq niveaux : donne le niveau qu'il faut à chaque compagnon d'équipage.",
       "Reader and five card levels: give each crew mate the level they need.")),
    q('eng_se_biometrie', 'eng_se_renforceur', 'p', [sc('retinal_scanner'), sc('scanner_door_item')], ("La biométrie", "Retina Scanner"),
      ("Le scanner de rétine s'ouvre quand tu le regardes, et toi seul.", "The retinal scanner opens when you, and only you, look at it.")),
    q('eng_se_modules', 'eng_se_digicode eng_se_cartes', 'n', [sc('whitelist_module'), sc('smart_module'), sc('universal_block_modifier')], ("Les modules", "Modules"),
      ("Liste blanche pour les amis, module intelligent, modificateur universel : chaque bloc se personnalise.",
       "Allowlist for friends, smart module, universal modifier: customise every block.")),
    q('eng_se_camera', 'eng_se_renforceur', 'n', sc('camera_monitor'), ("Le moniteur", "Camera Monitor"),
      ("Lié à des caméras de surveillance (30 au plus), il montre leur vue en direct.", "Bound to security cameras (up to 30), it shows their live feeds.")),
    q('eng_se_radar', 'eng_se_entree', 'p', [sc('portable_radar'), sc('alarm'), sc('motion_activated_light')], ("La surveillance", "Surveillance"),
      ("Le radar te prévient par message, l'alarme hurle, la lampe s'allume au passage.", "The radar messages you, the alarm wails, the light snaps on.")),
    q('eng_se_mines', 'eng_se_entree', 'n', [sc('mine', 8), sc('wire_cutters')], ("Le champ de mines", "Minefield"),
      ("Les mines explosent au moindre pas ; la pince coupante les désamorce. Les fausses pierres et faux minerais piègent les voleurs.",
       "Mines blow at a step; wire cutters defuse them. Fake stone and ore mines catch thieves.")),
    q('eng_se_claymore', 'eng_se_mines', 'p', [sc('bouncing_betty', 2), sc('claymore', 2)], ("Les pièges", "Claymores"),
      ("La mine bondissante saute avant d'exploser ; la claymore frappe à 5 blocs devant elle.",
       "The bouncing betty leaps before bursting; the claymore strikes 5 blocks ahead.")),
    q('eng_se_commande', 'eng_se_mines', 'p', sc('remote_access_mine'), ("La télécommande", "Mine Remote"),
      ("Lie tes mines à l'outil et gère-les à distance.", "Bind mines to it and control them from afar.")),
    q('eng_se_sentinelle', 'eng_se_renforceur eng_se_radar', 'f', [sc('sentry'), sc('remote_access_sentry')], ("La sentinelle", "Sentry"),
      ("Une tourelle aux munitions infinies ; pose un coffre à code dessous pour changer de projectile. La forteresse est close.",
       "A turret with infinite bullets; a locked chest below changes its ammo. The fortress is sealed.")),
    q('eng_se_codes', 'eng_se_modules', 'g', sc('codebreaker'), ("Le casseur de codes", "Codebreaker"),
      ("Avec une étoile du Nether : il force digicodes et lecteurs (5 usages). Garde tes propres codes secrets !",
       "With a nether star: it cracks keypads and readers (5 uses). Keep your own codes secret!")),
]

# --------------------------------------------------------------------------------------------------------------
GRID_ELECTRICITE = '''
. multimetre condensateur . . lave demarreur
base . crafteur alternateur moteur tesla
. laminoir fils . accumulateur interface
. . tiges connecteur grand
'''
GRID_DIESEL = '''
. fermenteur vegetal biodiesel . . geant
atelier scanner . . distillation moteur silencieux
. . derrick brut baril bruleur modulaire
. . . . asphalte lance
'''
GRID_CONNECTE = '''
. . . . batterie pulsation
. manivelle . surcharge puce tableau
entree cuve frein centrifuge rapport laiton
. atelier catalyseur livre imprimante
. . silo pont enchanteur
. . . . goulotte
'''
GRID_CANONS = '''
. . . . bronze acier
. . fonte creuset coulee
atelier moules . sable . tubes
. . foreuse affut charger . tir
. . poudre boulet obus fusee
'''
GRID_RADAR = '''
. . . ressort
. . fonte munitions chargeur
entree atelier radar guidee . . tourelle
. . affut . ecran reseau jumelles
'''
GRID_RESEAU = '''
. . . . secours
. . . disjoncteur cloture
. . solaire batterie lampes eolienne grande
entree outils compteur pylones transfo ville
'''
GRID_MTR = '''
entree ascenseur . . . clef
. noeud connecteur signaux portes billet autres
. . . quai tableau info station
'''
GRID_AUTO = '''
. . . colza . generatrice
. moteur generateur methanol carburant station
entree . roues . voiture route
. reservoir kit atelier . conteneur
'''
GRID_MTS = '''
. . . . roues carburant electrique
. . . pieces moteurbench moteur voiture
manuel . outils . etabli avion
. . . . . peinture
'''
GRID_FRET = '''
. . wagons locomotive aiguillage ligne
chaine remorqueur peniche quais peche electrique
. . route guides fluide
'''
GRID_ARMES = '''
table caisse munitions industrielle tactique . acier
. . tourelle laser deployeur laiton
. arme cible
. . vitrine accessoires
'''
GRID_FORGE = '''
etabli marteau bois acier fer lame maitre
. . forge . armure
. . . . nether
'''
GRID_SECURITE = '''
. . . commande
. . mines claymore
entree radar . coffre
. . panneau digicode porte sentinelle
. renforceur . cartes modules codes
. . biometrie camera
'''

CHAPTERS = [
    chapter('engins_electricite', 60, 'createaddition:alternator', ('Rotation et courant', 'Rotation and Power'),
            ("Fils, moteurs et batteries.", "Wires, motors and batteries."), ELECTRICITE, GRID_ELECTRICITE, 'eng_el_'),
    chapter('engins_diesel', 61, 'createdieselgenerators:diesel_engine', ('Le pétrole', 'Oil and Engines'),
            ("Puiser, distiller, brûler.", "Drill, distil, burn."), DIESEL, GRID_DIESEL, 'eng_di_'),
    chapter('engins_connecte', 62, 'create_connected:six_way_gearbox', ('L’atelier étendu', 'Extended Workshop'),
            ("Transmissions, stockage et enchantement.", "Gearing, storage and enchanting."), CONNECTE, GRID_CONNECTE, 'eng_co_'),
    chapter('engins_canons', 63, 'createbigcannons:cannon_mount', ('Les grands canons', 'Big Cannons'),
            ("Fondre, forer, charger, tirer.", "Cast, bore, load, fire."), CANONS, GRID_CANONS, 'eng_ca_'),
    chapter('engins_radar', 64, 'create_radar:monitor', ('Autocanons et radars', 'Autocannons and Radar'),
            ("Une défense qui vise seule.", "Defences that aim themselves."), RADAR, GRID_RADAR, 'eng_ra_'),
    chapter('engins_reseau', 65, 'light_bulb_addon_create_crafts_and__addions:industrial_lamp', ('Le réseau électrique', 'The Power Grid'),
            ("Produire, protéger, éclairer.", "Generate, protect, light."), RESEAU, GRID_RESEAU, 'eng_re_'),
    chapter('engins_mtr', 66, 'mtr:dashboard', ('Le métro', 'Metro Lines'),
            ("Des lignes, des gares et des voyageurs.", "Lines, stations and riders."), MTR, GRID_MTR, 'eng_mt_'),
    chapter('engins_auto', 67, 'car:wheel', ('La voiture', 'The Car'),
            ("Assembler, cultiver le carburant, rouler.", "Assemble, farm fuel, drive."), AUTO, GRID_AUTO, 'eng_au_'),
    chapter('engins_mts', 68, 'mts:mts.wrench', ('Les grands véhicules', 'Immersive Vehicles'),
            ("Voitures et avions montés aux établis.", "Bench-built cars and planes."), MTS, GRID_MTS, 'eng_vi_'),
    chapter('engins_fret', 69, 'littlelogistics:tug', ('Péniches et fret', 'Barges and Freight'),
            ("La marchandise circule sans toi.", "Goods move without you."), FRET, GRID_FRET, 'eng_fr_'),
    chapter('engins_armes', 70, 'tacz:gun_smith_table', ('Armes et tourelles', 'Guns and Turrets'),
            ("De l'armurier à la tourelle.", "From gunsmith to turret."), ARMES, GRID_ARMES, 'eng_ar_'),
    chapter('engins_forge', 71, 'megasarms:forge_block', ('La forge des lames', 'The Blade Forge'),
            ("Marteaux, forges et acier.", "Hammers, forges and steel."), FORGE, GRID_FORGE, 'eng_fo_'),
    chapter('engins_securite', 72, 'securitycraft:keypad_frame', ('La forteresse', 'The Fortress'),
            ("Codes, caméras et pièges.", "Codes, cameras and traps."), SECURITE, GRID_SECURITE, 'eng_se_'),
]
