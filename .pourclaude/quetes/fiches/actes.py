"""La colonne vertébrale : les trois Actes et les systèmes propres à Skyzer Beyond.

L'Acte de l'équipe est fixé par le mod, pas par les quêtes : le Nether ouvre l'Acte II, la première dimension
`ad_astra:*` ou `skyzer_beyond:*` ouvre l'Acte III (configuration serveur chronicles.act_dimensions). Aucune quête
n'a donc besoin de sets_act.
"""
from fiche import chapter, quest as q

S = 'skyzer_beyond:'
AA = 'ad_astra:'


def sb(name):
    return S + name


def it(name, n=1):
    return ('item', name if ':' in name else S + name, n)


def kill(name, n=1):
    return ('kill', sb(name), n)


def ruine(name):
    return ('structure', S + 'ruins/' + name)


CHECK = ('check',)

SOURCES = [
    # géodes sous terre (placed_feature sap_geode), coffres des Ruines de Sève et d'Étoiles
    sb('sap_crystal'),
    # coffres et Gardien des Étoiles, Lune skyzéenne (minerai, météorites)
    sb('raw_fusionite'),
    # Cœurs et reliques : butin des Gardiens, donné par le code du mod
    sb('seve_heart'), sb('gear_heart'), sb('stellar_heart'), sb('sap_talisman'), sb('gear_bracer'),
    sb('broken_astrolabe'), sb('echo_crown'),
    # récompense de la collection du Codex « Résonance » (config codex/resonance.json)
    sb('resonance_compass'),
    # recettes forge:conditional (fusion.enabled = true) que le contrôle ne lit pas
    sb('fusion_casing'), sb('fusion_frame'), sb('fusion_core'), sb('fusion_mana_port'), sb('fusion_energy_port'),
    sb('fusion_kinetic_port'), sb('fusion_item_port'),
    # terminaux de commande : forge:conditional aussi (demandés par la quête du saut dimensionnel)
    sb('terminal_commande'),
    # assemblée sur l'établi de la NASA, format que le contrôle ne lit pas
    sb('tier_5_rocket'),
    # Cité Figée : blocs du monde et butin des habitants
    sb('eternal_frost_shard'), sb('memory_crystal'),
    # habitants de la Lune skyzéenne
    sb('regolith_fleece'), sb('umbral_essence'),
    # infuseur métallurgique de Mekanism : l'ingrédient chimique est pris pour un tag d'objets par le contrôle
    sb('messenger_speed_upgrade_3'), sb('messenger_cargo_upgrade_3'),
    # seau rempli au congélateur cryogénique (recette de fluide)
    AA + 'cryo_fuel_bucket',
]


# --- Acte I : l'Éveil de la Sève --------------------------------------------------------------------------------

SEVE = [
    q('act_seve_debut', '', 'p', CHECK, ("L'Éveil de la Sève", 'The Sap Awakens'),
      ("Les Skyzer ont disparu en une nuit, la **Rupture**. La Sève remonte, et avec elle leurs ruines et leurs Gardiens.\n"
       "Ces trois Actes sont le fil de ton histoire : rien n'est verrouillé. Le **Nether** ouvre l'Acte II, ton premier voyage dans l'espace ouvre l'Acte III. Le livre s'ouvre avec la touche **K**.",
       "The Skyzer vanished overnight: the **Rupture**. The Sap is rising again, and with it their ruins and Guardians.\n"
       "These three Acts are the thread of your story: nothing is locked. The **Nether** opens Act II, your first trip into space opens Act III. Press **K** to open the book."),
      icon=sb('chronicles_book')),
    q('act_seve_cristal', 'act_seve_debut', 'p', it('sap_crystal', 4), ('La Sève cristallisée', 'Crystal Sap'),
      ("Des **géodes** enfouies entre les altitudes -16 et 40 en sont tapissées, comme l'améthyste. Les coffres des Ruines de Sève en gardent aussi. Elle sert aux terminaux, aux portes des Ruines et à la Fusion.",
       "**Geodes** buried between Y 40 and -16 are lined with it, like amethyst. Sap Ruin chests hold some too. It feeds the terminals, the ruin doors and Fusion.")),
    q('act_seve_bloc', 'act_seve_cristal', 'p', it('sap_crystal_block', 4), ('La réserve de Sève', 'Sap Stores'),
      ("Quatre cristaux font un bloc. Garde une réserve : les portes à Sève en consomment, les ponts de la Cité Figée aussi, bien plus tard.",
       "Four crystals make a block. Keep a stock: sap doors consume them, and so do the Frozen City bridges, much later.")),
    q('act_seve_relais', 'act_seve_debut', 'p', it('relais_postal'), ('Le Relais postal', 'Post Relay'),
      ("Papier, deux tôles de fer, un coffre et de l'alliage d'andésite. Envoie des colis aux autres joueurs, même absents ; le butin que tu ne peux pas prendre t'arrive aussi par le **courrier**.",
       "Paper, two iron sheets, a chest and andesite alloy. Send parcels to other players, even offline; loot you cannot carry also reaches you by **mail**.")),
    q('act_seve_petite', 'act_seve_debut', 'p', ruine('seve/small'), ('Un autel envahi', 'Overgrown Shrine'),
      ("Forêts et jungles cachent les **Sanctuaires de la Sève**. La petite ruine n'a qu'un coffre. Ouvrir un coffre ou casser un bloc fait de toi un **pillard** : les Sentinelles du lieu t'en voudront pour de bon.",
       "Forests and jungles hide the **Sap Sanctuaries**. The small ruin holds one chest. Opening a chest or breaking a block makes you a **looter**: its Sentinels will hold it against you."),
      icon=sb('skyzer_stone')),
    q('act_seve_gardes', 'act_seve_petite', 'p', kill('sentinel_warden', 3), ('Les veilleurs', 'The Wardens'),
      ("La **Sentinelle gardienne** combat au corps à corps. Elle reste calme tant que tu ne frappes ni ne pilles. Elle laisse du cuivre et de la Sève.",
       "The **Sentinel Warden** fights in melee. It stays calm until you strike or loot. It drops copper and Sap."),
      icon=sb('cracked_skyzer_bricks')),
    q('act_seve_moyenne', 'act_seve_petite', 'n', ruine('seve/medium'), ('La porte à Sève', 'The Sap Door'),
      ("Une ruine moyenne a une énigme. Près de la porte, un **socle** : sans levier, donne-lui un cristal ; avec trois leviers, tire-les dans l'ordre des bougies, une, deux puis trois.",
       "A medium ruin has a puzzle. Near the door stands a **socket**: without levers, feed it a crystal; with three levers, pull them in candle order, one, two then three."),
      icon=sb('sap_door')),
    q('act_seve_lanceurs', 'act_seve_moyenne', 'p', kill('sentinel_sapcaster', 3), ('Les lanceurs de Sève', 'The Sapcasters'),
      ("La **Sentinelle à Sève** tire de loin : cherche un mur, approche par les angles, ou réponds à l'arc.",
       "The **Sapcaster** shoots from afar: use walls, close in from the corners, or answer with a bow."),
      icon=sb('sap_crystal_cluster')),
    q('act_seve_drones', 'act_seve_moyenne', 'p', kill('sentinel_drone', 5), ("L'essaim", 'The Swarm'),
      ("Les **drones** sont fragiles mais nombreux, et laissent des tôles de fer. Une arme rapide fait mieux qu'une lourde.",
       "**Drones** are frail but many, and drop iron sheets. A quick weapon beats a heavy one."),
      icon='create:iron_sheet'),
    q('act_seve_boussole', 'act_seve_moyenne', 'n', it('resonance_compass'), ('La boussole', 'Resonance Compass'),
      ("Trois fragments de la collection **Résonance** du Codex la donnent : coffres des ruines moyennes et grandes, parfois des grands donjons. Elle pointe l'arène d'un Gardien et dit si tu l'as déjà vaincu. Utile, pas obligatoire.",
       "Three fragments of the Codex **Resonance** collection grant it: medium and large ruin chests, sometimes big dungeons. It points to a Guardian arena and says if you already beat it. Handy, not required.")),
    q('act_seve_complexe', 'act_seve_lanceurs act_seve_drones', 'n', ruine('seve/complex'), ('Le grand Sanctuaire', 'Great Sanctuary'),
      ("Le **grand complexe** est rare : compte quelques milliers de blocs. La boussole et le **Tableau des rumeurs** de la Taverne aident. Un Colosse le garde, et son cœur abrite une arène.",
       "The **great complex** is rare: expect a few thousand blocks. The compass and the Tavern **rumour board** help. A Colossus guards it, and its heart holds an arena."),
      icon=sb('chiseled_skyzer_stone')),
    q('act_seve_colosse', 'act_seve_complexe', 'n', kill('sentinel_colossus'), ('Le Colosse', 'The Colossus'),
      ("La plus lourde des Sentinelles. Viens avec une armure enchantée et de quoi manger ; elle laisse de la Sève et de la Fusionite brute.",
       "The heaviest Sentinel. Bring enchanted armour and food; it drops Sap and raw Fusionite."),
      icon=sb('polished_skyzer_stone')),
    q('act_seve_coeur', 'act_seve_complexe', 'g', it('seve_heart'), ('Vélarbre', 'Velarbre'),
      ("**Vélarbre**, Gardien de la Sève : mêlée, racines, pollen empoisonné. Les coups d'une machine ou de l'extérieur ne comptent pas. Chacun qui inflige 2 % de sa vie reçoit **son** Cœur, jamais consommé par la Fusion. Garde-le.",
       "**Velarbre**, Guardian of the Sap: melee, roots, poisonous pollen. Damage from machines or from outside does not count. Everyone dealing 2% of its health gets **their own** Heart, never consumed by Fusion. Keep it.")),
    q('act_seve_talisman', 'act_seve_coeur', 'p', it('sap_talisman'), ('Talisman de la Sève', 'Sap Talisman'),
      ("Une chance sur quatre à chaque victoire ; l'arène se réarme après 30 minutes. Porté en relique, il te soigne quand personne ne te frappe depuis quelques secondes.",
       "One chance in four per victory; the arena rearms after 30 minutes. Worn as a relic, it heals you once you have taken no damage for a few seconds.")),
    q('act_seve_nether', 'act_seve_debut', 'g', ('dimension', 'minecraft:the_nether'), ('Au-delà de la Sève', 'Beyond the Sap'),
      ("Franchis un portail du **Nether**. Ton équipe passe à l'**Acte II** : les Contrats demandent alors aussi Create, Mekanism et l'ingénierie. Le brûleur à Blaze, clé du laiton, t'attend là-bas.",
       "Step through a **Nether** portal. Your team reaches **Act II**: Contracts then also ask for Create, Mekanism and engineering. The Blaze Burner, key to brass, waits there."),
      icon='minecraft:flint_and_steel'),
]

GRID_SEVE = '''
.      cristal  bloc      .         .        .
.      relais   .         .         .        .
debut  petite   moyenne   lanceurs  complexe coeur    talisman
.      .        gardes    drones    .        colosse
.      .        .         boussole  .        .
.      nether   .         .         .        .
'''

# --- Acte II : le Règne de l'Engrenage --------------------------------------------------------------------------

ENGRENAGE = [
    q('act_eng_debut', '', 'p', CHECK, ("Règne de l'Engrenage", 'Reign of the Gear'),
      ("Les Skyzer ont bâti des ateliers qui tournaient seuls. Leurs ruines, leur Gardien et leurs **Messagers** sont à reprendre. Les machines Create et Mekanism ont leurs propres chapitres en Technologie.",
       "The Skyzer built workshops that ran themselves. Their ruins, Guardian and **Messengers** are yours to reclaim. Create and Mekanism machines have their own Technology chapters."),
      icon=sb('gear_heart')),
    q('act_eng_moyenne', 'act_eng_debut', 'p', ruine('engrenage/medium'), ('Atelier enfoui', 'Buried Workshop'),
      ("Les **Ateliers de l'Engrenage** dorment sous les montagnes et les collines. Leurs coffres gardent du laiton, de l'alliage d'andésite et, rarement, un mécanisme de précision.",
       "**Gear Workshops** sleep under mountains and hills. Their chests hold brass, andesite alloy and, rarely, a precision mechanism."),
      icon='create:brass_ingot'),
    q('act_eng_complexe', 'act_eng_moyenne', 'n', ruine('engrenage/complex'), ('La grande Forge', 'The Great Forge'),
      ("Le grand complexe de l'Engrenage, rare et bien gardé. Boussole de résonance et rumeurs de la Taverne mènent à son arène.",
       "The great Gear complex, rare and well guarded. The Resonance Compass and Tavern rumours lead to its arena."),
      icon=sb('chiseled_skyzer_stone')),
    q('act_eng_coeur', 'act_eng_complexe', 'g', it('gear_heart'), ('Forgeaxe', 'Forgeaxe'),
      ("**Forgeaxe** charge, frappe le sol en onde de choc et surchauffe. Plus armé que Vélarbre : esquive de côté, frappe entre deux charges. Il donne le **Cœur d'Engrenage**, nécessaire à la Fusion.",
       "**Forgeaxe** charges, slams shockwaves and overheats. Tougher than Velarbre: sidestep and strike between charges. It gives the **Gear Heart**, needed for Fusion.")),
    q('act_eng_brassard', 'act_eng_coeur', 'p', it('gear_bracer'), ('Le brassard', 'Gear Bracer'),
      ("La relique de Forgeaxe, une chance sur quatre : tu mines 20 % plus vite.",
       "Forgeaxe's relic, one chance in four: you mine 20% faster.")),
    q('act_eng_automate', 'act_eng_moyenne', 'n', kill('rogue_automaton'), ("L'Automate dévoyé", 'Rogue Automaton'),
      ("Un mini-boss qui erre dans les montagnes et les badlands. Il charge, puis passe en surtension à mi-vie. Chaque combattant a son butin : laiton, chitine, parfois une relique.",
       "A mini-boss roaming mountains and badlands. It charges, then overloads at half health. Every fighter gets their own loot: brass, chitin, sometimes a relic."),
      icon='create:brass_ingot'),
    q('act_eng_vitesse', 'act_eng_debut', 'n', it('messenger_speed_upgrade_1'), ('Messager : vitesse', 'Faster Messenger'),
      ("Hélice, laiton, mécanisme de précision et tube, aux **crafteurs mécaniques**. Place l'amélioration dans ton terminal : tes commandes arrivent plus vite. Les épaves de la Lune en laissent aussi.",
       "Propeller, brass, precision mechanism and electron tube, in **mechanical crafters**. Slot it into your terminal: orders arrive sooner. Moon wrecks drop them too.")),
    q('act_eng_soute', 'act_eng_debut', 'p', it('messenger_cargo_upgrade_1'), ('Messager : soute', 'Bigger Cargo'),
      ("Quatre lingots de laiton, quatre goulottes et une réserve : chaque vol emporte davantage.",
       "Four brass ingots, four chutes and an item vault: each flight carries more.")),
    q('act_eng_vitesse3', 'act_eng_vitesse', 'n', it('messenger_speed_upgrade_3'), ('Vitesse III', 'Speed III'),
      ("Dans un **infuseur métallurgique** de Mekanism : la vitesse I infusée de redstone donne la II, puis de diamant la III. Les améliorations ultimes partiront de là.",
       "In a Mekanism **metallurgic infuser**: Speed I infused with redstone gives II, then with diamond III. The ultimate upgrades start from it.")),
    q('act_eng_soute3', 'act_eng_soute', 'p', it('messenger_cargo_upgrade_3'), ('Soute III', 'Cargo III'),
      ("Même chemin dans l'infuseur : de l'or pour la soute II, de l'obsidienne raffinée pour la III.",
       "Same path in the infuser: gold for Cargo II, refined obsidian for Cargo III.")),
    q('act_eng_essaim', 'act_eng_vitesse act_eng_soute', 'n', it('messenger_swarm_upgrade'), ("L'Essaim", 'The Swarm Upgrade'),
      ("Quatre circuits avancés, quatre hélices et un carter de laiton : plusieurs Messagers volent à la fois pour toi.",
       "Four advanced circuits, four propellers and a brass casing: several Messengers fly for you at once.")),
    q('act_eng_saut', 'act_eng_essaim', 'n', it('messenger_dimensional_jump_upgrade'), ('Saut dimensionnel', 'Dimensional Jump'),
      ("Quatre perles de l'Ender, quatre cœurs de téléportation et un mécanisme de précision. Les commandes venues d'une autre dimension sont bien moins pénalisées.",
       "Four ender pearls, four teleportation cores and a precision mechanism. Orders coming from another dimension are penalised far less.")),
]

GRID_ENGRENAGE = '''
.      moyenne  complexe  coeur     brassard
debut  .        automate  .         .
.      vitesse  vitesse3  .         .
.      .        essaim    saut      .
.      soute    soute3    .         .
'''

# --- Acte II : l'Entrepôt ---------------------------------------------------------------------------------------

ENTREPOT = [
    q('act_ent_rail', '', 'n', it('warehouse_rail', 24), ("L'Entrepôt : le rail", 'Warehouse Rails'),
      ("L'**Entrepôt** range et rapporte tes objets avec des robots, les **Porteurs**. Tout commence par des rails : six lingots de fer et une dalle de bois en donnent douze.",
       "The **Warehouse** stores and fetches your items with robots called **Porters**. It starts with rails: six iron ingots and a wooden slab give twelve.")),
    q('act_ent_rack', 'act_ent_rail', 'p', it('warehouse_rack', 8), ('Les racks', 'Racks'),
      ("Fer, planches et un coffre. Empile-les le long du rail, façade vers lui : le Porteur monte jusqu'à 16 blocs. Quatre cases par rack, un type d'objet par case ; cassé, il garde tout.",
       "Iron, planks and a chest. Stack them along the rail, facing it: the Porter reaches 16 blocks up. Four slots per rack, one item type each; broken, it keeps everything.")),
    q('act_ent_garage', 'act_ent_rail', 'n', it('warehouse_garage'), ('Le Garage', 'Porter Garage'),
      ("Tôles de fer, piston, deux tubes, carter de laiton et bloc de redstone. Sa porte touche le rail : le Porteur y habite. Branche de l'énergie, sinon il va quatre fois moins vite.",
       "Iron sheets, a piston, two tubes, a brass casing and a redstone block. Its door touches the rail: the Porter lives there. Power it, or it moves four times slower.")),
    q('act_ent_hub', 'act_ent_rail', 'n', it('warehouse_hub'), ("Le Hub d'échange", 'Exchange Hub'),
      ("Posé contre le rail, c'est là que tu déposes et que tu demandes. Un objet demandé t'est réservé 5 minutes.",
       "Placed against the rail, this is where you deposit and request. A requested item is held for you for 5 minutes.")),
    q('act_ent_cable', 'act_ent_rack act_ent_garage act_ent_hub', 'p', it('warehouse_cable', 12), ('Les câbles', 'Data Cables'),
      ("Cuivre et redstone. Le câble relie Garage, Hub et terminaux ; des blocs collés n'en ont pas besoin. Ton premier Entrepôt tourne !",
       "Copper and redstone. Cables link the Garage, Hub and terminals; touching blocks need none. Your first Warehouse runs!")),
    q('act_ent_panneau', 'act_ent_cable', 'n', it('warehouse_panel'), ('Le Panneau', 'Management Panel'),
      ("Stock, plan, commandes en cours, zones des Porteurs : tout se règle ici. Un rack presque plein fait rougir sa jauge.",
       "Stock, map, running orders, Porter zones: everything is set here. Nearly full racks turn its gauge red.")),
    q('act_ent_coupler', 'act_ent_cable', 'p', it('warehouse_importer'), ("L'Importeur", 'Importer'),
      ("Collé à un coffre ou à une machine, il vide son contenu dans l'Entrepôt. Il lui faut un rail devant et un câble. Tu peux choisir quoi prendre.",
       "Placed against a chest or machine, it empties it into the Warehouse. It needs a rail in front and a cable. You may filter what it takes.")),
    q('act_ent_export', 'act_ent_coupler', 'p', it('warehouse_exporter'), ("L'Exporteur", 'Exporter'),
      ("Le sens inverse : il remplit un coffre avec les objets choisis, en laissant toujours dans l'Entrepôt le stock que tu veux garder.",
       "The reverse: it fills a chest with chosen items, always leaving the stock you want to keep.")),
    q('act_ent_kitfer', 'act_ent_cable', 'p', [it('warehouse_kit_iron', 4), it('warehouse_kit_diamond', 1)], ('Des racks plus grands', 'Bigger Racks'),
      ("Un **kit** améliore un rack posé et plein d'un simple clic droit : huit lingots ou gemmes et des barreaux de fer. Cuivre, fer, or, diamant, netherite, émeraude, puis les kits des trois Ordres.",
       "A **kit** upgrades a placed, full rack with one right-click: eight ingots or gems and iron bars. Copper, iron, gold, diamond, netherite, emerald, then the three Order kits.")),
    q('act_ent_moteur', 'act_ent_panneau', 'p', [it('warehouse_motor'), it('warehouse_arm')], ('Porteurs rapides', 'Faster Porters'),
      ("Clic droit sur le Garage avec un **Moteur rapide** ou un **Bras rapide** : jusqu'à trois de chaque. Et un second Garage ajoute un second Porteur.",
       "Right-click the Garage with a **Fast Motor** or **Fast Arm**: up to three of each. A second Garage adds a second Porter.")),
    q('act_ent_etages', 'act_ent_panneau', 'p', [it('warehouse_slope', 3), it('warehouse_lift', 4)], ('Les étages', 'Floors'),
      ("La **pente** monte d'un bloc par bloc ; le **monte-charge** s'arrête à chaque hauteur où un rail le touche. Ton Entrepôt peut grimper.",
       "The **slope** climbs one block per block; the **lift** stops at every height a rail reaches. Your Warehouse can grow upward.")),
    q('act_ent_depot', 'act_ent_panneau', 'n', [it('warehouse_output'), it('warehouse_craft_station')], ('La fabrication', 'Auto Crafting'),
      ("La **Station de craft** fabrique à l'établi ; ce qui sort t'attend au **Terminal de dépôt**. Dessine la recette, dis combien, les Porteurs apportent les ingrédients.",
       "The **Craft Station** crafts table recipes; results wait at the **Output Terminal**. Draw the recipe, pick a count, Porters bring the ingredients.")),
    q('act_ent_auto', 'act_ent_depot act_ent_coupler', 'g', [it('warehouse_coupler'), it('warehouse_automation'), it('recipe_card', 8)],
      ('Machines liées', 'Linked Machines'),
      ("Un **Coupleur** par machine (four, Create, Mekanism...), puis des **cartes de recette** dans la **Station d'automatisation**. L'Entrepôt enchaîne alors seul les étapes d'un objet demandé. L'énergie de la machine reste à ta charge.",
       "One **Coupler** per machine (furnace, Create, Mekanism...), then **recipe cards** in the **Automation Station**. The Warehouse then chains the steps by itself. Powering the machine is still on you.")),
    q('act_ent_vigie', 'act_ent_panneau', 'p', it('stock_watcher'), ('La Vigie', 'Watchtower'),
      ("Reliée par câble, elle émet de la redstone quand un stock passe sous ou au-dessus d'un seuil : de quoi lancer une ferme ou allumer une alerte.",
       "Linked by cable, it emits redstone when a stock goes below or above a threshold: start a farm or light an alarm.")),
    q('act_ent_cuve', 'act_ent_kitfer', 'p', [it('warehouse_tank'), it('warehouse_compactor')], ('Cuves et compacteur', 'Tanks and Compactor'),
      ("La **Cuve** range quatre fluides à la place d'un rack. Le **Rack compacteur** tient pépites, lingots et blocs ensemble : dépose des lingots, demande des blocs.",
       "The **Tank** holds four fluids in place of a rack. The **Compactor** keeps nuggets, ingots and blocks together: deposit ingots, ask for blocks.")),
    q('act_ent_puce', 'act_ent_panneau', 'n', [it('warehouse_registrar'), it('warehouse_chip')], ('La puce de lien', 'Link Chip'),
      ("Clique le **Terminal d'enregistrement** avec une puce vierge : elle retient ton Entrepôt. La puce ne donne aucun droit à un étranger.",
       "Click the **Registrar** with a blank chip: it remembers your Warehouse. The chip grants a stranger no rights.")),
    q('act_ent_tablette', 'act_ent_puce', 'p', it('warehouse_tablet'), ('La Tablette', 'The Tablet'),
      ("Ton stock dans la poche, où que tu sois : consulte et lance des fabrications. Aucun objet n'y passe.",
       "Your stock in your pocket, wherever you are: browse and start crafts. No item travels through it.")),
    q('act_ent_distant', 'act_ent_puce', 'g', it('warehouse_remote'), ('Terminal distant', 'Remote Terminal'),
      ("Mets-y ta puce et de l'énergie : il reçoit et envoie des objets, même depuis une autre dimension (50 000 FE la pile, 200 000 d'un monde à l'autre). Emporte-le sur la Lune.",
       "Give it your chip and power: it sends and receives items, even across dimensions (50,000 FE per stack, 200,000 between worlds). Take it to the Moon.")),
]

GRID_ENTREPOT = '''
.     rack    .      .        .         .        .
.     .       .      kitfer   cuve      .        .
.     .       .      .        etages    .        .
.     .       .      .        moteur    .        .
rail  garage  cable  panneau  depot     auto     .
.     hub     .      coupler  export    .        .
.     .       .      .        vigie     .        .
.     .       .      .        puce      tablette .
.     .       .      .        .         distant  .
'''

# --- Acte III : les Étoiles et la Fusion ------------------------------------------------------------------------

FUSION = [
    q('act_fus_ruine', '', 'p', ruine('etoiles/medium'), ('Observatoire brisé', 'Broken Observatory'),
      ("Les **Observatoires des Étoiles** se dressent dans les badlands, les déserts et les montagnes. Leurs coffres sont la première source de **Fusionite brute** : pilles-en plusieurs.",
       "**Star Observatories** stand in badlands, deserts and mountains. Their chests are your first source of **raw Fusionite**: raid several."),
      icon=sb('skyzer_bricks')),
    q('act_fus_brute', 'act_fus_ruine', 'p', it('raw_fusionite', 16), ('Fusionite brute', 'Raw Fusionite'),
      ("Coffres d'Étoiles, Colosses, Héraut de la Rupture, Astréon. Plus tard, la Lune skyzéenne en regorge. La fusée en demandera beaucoup : prévois large.",
       "Star chests, Colossi, the Rupture Herald, Astreon. Later, the Skyzer Moon is full of it. The rocket will ask for a lot: plan ahead.")),
    q('act_fus_astreon', 'act_fus_ruine', 'g', it('stellar_heart'), ('Astréon', 'Astreon'),
      ("Dans le grand complexe des Étoiles. **Astréon** vole, tire des traits stellaires, fait pleuvoir des étoiles et inverse la gravité. Arc puissant, amortisseur de chute, et des amis. Il laisse le **Cœur stellaire** et de la Fusionite.",
       "In the great Star complex. **Astreon** flies, fires star bolts, calls star rain and flips gravity. A strong bow, fall protection and friends. It drops the **Stellar Heart** and Fusionite.")),
    q('act_fus_astrolabe', 'act_fus_astreon', 'p', it('broken_astrolabe'), ("L'Astrolabe", 'Broken Astrolabe'),
      ("La relique d'Astréon, une chance sur quatre : tes chutes font deux fois moins mal. Précieux sur les îles de la Cité.",
       "Astreon's relic, one chance in four: falls hurt half as much. Precious on the City's islands.")),
    q('act_fus_carcasse', '', 'n', it('fusion_casing', 16), ('Les carcasses', 'Fusion Casings'),
      ("Pour rejoindre le **système Skyzer**, il faut la **Fusion** : mana, énergie et rotation réunies. Lingots de laiton, ardoise des abîmes polie et un cristal de Sève donnent quatre carcasses ; la coque du réacteur en demande 22, cadres compris.",
       "To reach the **Skyzer system** you need **Fusion**: mana, energy and rotation together. Brass ingots, polished deepslate and a Sap crystal make four casings; the reactor shell needs 22, frames included.")),
    q('act_fus_cadre', 'act_fus_carcasse', 'p', it('fusion_frame', 8), ('Les cadres vitrés', 'Fusion Frames'),
      ("Quatre carcasses et quatre verres font huit cadres : la coque tient, et tu vois la machine tourner.",
       "Four casings and four glass make eight frames: the shell holds and you can watch it run.")),
    q('act_fus_noyau', 'act_fus_carcasse', 'g', it('fusion_core'), ('Le Noyau de Fusion', 'Fusion Core'),
      ("Quatre carcasses, un diamant de mana, un mécanisme de précision et un cristal de Sève. Il se place au milieu d'un côté du cube, face vers l'extérieur.",
       "Four casings, a mana diamond, a precision mechanism and a Sap crystal. It sits in the middle of one side of the cube, facing out.")),
    q('act_fus_ports', 'act_fus_noyau', 'n', [it('fusion_mana_port'), it('fusion_energy_port'), it('fusion_kinetic_port')], ('Les trois ports', 'The Three Ports'),
      ("Une carcasse plus un diffuseur de mana, un bloc de redstone ou un arbre. Au centre des autres faces du cube. Botania, ton énergie et Create alimentent la même machine.",
       "A casing plus a mana spreader, a redstone block or a shaft. Place them in the centre of the other faces. Botania, your power and Create feed one machine.")),
    q('act_fus_raffinee', 'act_fus_ports act_fus_brute', 'g', it('refined_fusionite', 16), ('Première fusion', 'First Fusion'),
      ("Cube 3×3×3 au centre **vide** ; l'écran du Noyau dit ce qui manque. Une brute donne une raffinée pour 5 000 de mana et 10 000 FE, à 16 tr/min. Aucun Cœur requis.",
       "A 3×3×3 cube with an **empty** centre; the Core screen says what is missing. One raw gives one refined for 5,000 mana and 10,000 FE at 16 RPM. No Heart needed.")),
    q('act_fus_objets', 'act_fus_ports', 'p', it('fusion_item_port', 2), ("Les ports d'objets", 'Item Ports'),
      ("Une carcasse et un entonnoir vanilla. Deux au plus par réacteur, pour l'alimenter et le vider sans les mains.",
       "A casing and a hopper. Two per reactor at most, to feed and empty it hands-free.")),
    q('act_fus_alliage', 'act_fus_raffinee', 'n', it('fusion_alloy_ingot', 16), ('Alliage de fusion', 'Fusion Alloy'),
      ("Deux Fusionites raffinées, un manacier et un laiton, à 32 tr/min. La base de tout ce qui suit.",
       "Two refined Fusionite, one manasteel and one brass at 32 RPM. The base of everything that follows.")),
    q('act_fus_stellaire', 'act_fus_alliage act_fus_astreon', 'g', it('stellar_alloy_ingot', 4), ('Alliage stellaire', 'Stellar Alloy'),
      ("Deux alliages de fusion, un **terracier** et une **calorite**, avec les **trois Cœurs** dans leurs cases : ils ne sont pas consommés. 128 tr/min, soit un réseau Create de 2 048 SU.",
       "Two fusion alloy, one **terrasteel** and one **calorite**, with the **three Hearts** in their slots: they are not consumed. 128 RPM, that is a 2,048 SU Create network.")),
    q('act_fus_blindage', 'act_fus_stellaire', 'n', it('fusion_plating', 6), ('Le blindage', 'Fusion Plating'),
      ("Deux alliages stellaires et quatre de fusion donnent deux blindages. La fusée de rang 5 en prend six ; les stations et la tenue davantage.",
       "Two stellar alloy and four fusion alloy give two plates. The tier 5 rocket takes six; stations and the suit take more.")),
    q('act_fus_moteur', 'act_fus_stellaire', 'n', it('fusion_engine'), ('Le moteur de Fusion', 'Fusion Engine'),
      ("Quatre alliages stellaires, un moteur d'ostrum et deux mécanismes de précision. Gourmande : 250 000 de mana, 500 000 FE, à 128 tr/min.",
       "Four stellar alloy, an ostrum engine and two precision mechanisms. Hungry: 250,000 mana, 500,000 FE at 128 RPM.")),
    q('act_fus_reservoir', 'act_fus_stellaire', 'n', it('fusion_tank', 2), ('Réservoirs de Fusion', 'Fusion Tanks'),
      ("Trois alliages stellaires autour d'un réservoir de calorite. Il en faut deux pour la fusée.",
       "Three stellar alloy around a calorite tank. The rocket needs two.")),
    q('act_fus_anneau', 'act_fus_stellaire', 'p', it('fusion_ring'), ('Anneau de Fusion', 'Fusion Ring'),
      ("Deux alliages stellaires et un diamant de mana : une relique d'armure et de robustesse pour le dernier voyage.",
       "Two stellar alloy and a mana diamond: a relic of armour and toughness for the last journey.")),
]

GRID_FUSION = '''
ruine     brute   astrolabe  .         .        .          blindage
.         astreon .          .         .        .          moteur
carcasse  noyau   ports      raffinee  alliage  stellaire  reservoir
.         cadre   .          objets    .        .          anneau
'''

# --- Acte III : le ciel -----------------------------------------------------------------------------------------

CIEL = [
    q('act_ciel_masque', '', 'n', [it('oxygen_mask'), it('oxygen_harness')], ('Masque et harnais', 'Mask and Harness'),
      ("**À faire avant tout vol, Lune d'Ad Astra comprise.** Une combinaison ne protège que dans l'**Équipement spatial** (dernier bouton à côté de l'inventaire), avec masque, harnais et réservoir. Ton armure reste sur toi.",
       "**Do this before any flight, Ad Astra's Moon included.** A space suit only protects inside **Space Equipment** (last button beside the inventory), with mask, harness and tank. Your armour stays on.")),
    q('act_ciel_bouteille', 'act_ciel_masque', 'n', it('oxygen_tank', 2), ('Réservoirs d’oxygène', 'Oxygen Tanks'),
      ("Plaques de desh et grande bouteille, ou essence d'ombre lunaire. Remplis-les au **chargeur d'oxygène**, glisses-en deux : « Respiration assurée » doit s'afficher. L'oxygène interne des combinaisons ne sert plus.",
       "Desh plates and a large gas tank, or lunar umbral essence. Fill them at the **oxygen loader**, slot two: the screen must say you can breathe. Suits' internal oxygen is no longer used.")),
    q('act_ciel_parachute', 'act_ciel_masque', 'p', it('parachute_module'), ('Module parachute', 'Parachute Module'),
      ("Laine, ficelle et plaques d'acier. Trois places de modules : celui-ci s'ouvre seul après quatre blocs de chute.",
       "Wool, string and steel plates. One of three module slots: it opens by itself after a four-block fall.")),
    q('act_ciel_thermique', 'act_ciel_bouteille', 'p', it('thermal_padding_module'), ('Doublure thermique', 'Thermal Padding'),
      ("Contre le froid des tempêtes de givre, et la chaleur avec une combinaison. La toison de régolithe la rend moins chère.",
       "Against the cold of frost storms, and heat with a suit. Regolith fleece makes it cheaper.")),
    q('act_ciel_propulseur', 'act_ciel_bouteille', 'n', it('propulsor_module'), ('Le propulseur', 'Propulsor'),
      ("Calorite et un bloc de redstone. Maintiens **Saut** en l'air pour monter ; il vide sa batterie. Il remplace le vol de la tenue à réacteurs.",
       "Calorite and a redstone block. Hold **Jump** in the air to rise; it drains its battery. It replaces the jet suit's flight.")),
    q('act_ciel_cryo', 'act_ciel_masque', 'n', [it(AA + 'cryo_freezer'), it(AA + 'cryo_fuel_bucket')], ('Le cryo-carburant', 'Cryo Fuel'),
      ("La fusée de rang 5 ne boit **que** du cryo-carburant. Le **congélateur cryogénique** le tire de la glace, mieux des éclats de glace de la Lune. Fais-en plusieurs seaux.",
       "The tier 5 rocket drinks **only** cryo fuel. The **cryo freezer** makes it from ice, best from Moon ice shards. Make several buckets.")),
    q('act_ciel_fusee', 'act_ciel_cryo act_ciel_bouteille', 'f', it('tier_5_rocket'), ('Fusée de rang 5', 'Tier 5 Rocket'),
      ("À l'**établi de la NASA** : un nez, quatre ailerons, six blindages, deux réservoirs et un moteur de Fusion. Elle seule atteint le **système Skyzer**.",
       "On the **NASA workbench**: a nose cone, four fins, six plates, two Fusion tanks and a Fusion engine. Only she reaches the **Skyzer system**.")),
    q('act_ciel_lune', 'act_ciel_fusee', 'g', ('dimension', sb('skyzer_moon')), ('La Lune skyzéenne', 'The Skyzer Moon'),
      ("Dans l'écran des planètes, choisis **Système Skyzer**. Gravité faible, ni air ni chaleur. Maintiens **Espace** pour freiner à la descente. Les Contrats de la Cité s'ouvrent.",
       "In the planet screen pick **Skyzer System**. Low gravity, no air, no warmth. Hold **Space** to brake on descent. City Contracts unlock."),
      icon=sb('lunar_regolith')),
    q('act_ciel_avantposte', 'act_ciel_lune', 'p', ('structure', sb('moon_outpost')), ('Avant-poste oublié', 'Lost Outpost'),
      ("Des bases abandonnées : Fusionite, pièces d'oxygène, plans du Codex, toison et essence d'ombre.",
       "Abandoned bases: Fusionite, oxygen parts, Codex plans, fleece and umbral essence."), icon=sb('lunar_stone')),
    q('act_ciel_epave', 'act_ciel_lune', 'p', ('structure', sb('moon_messenger_wreck')), ('Messager écrasé', 'Messenger Wreck'),
      ("Des drones vieux d'un âge. Démonte l'épave : améliorations de Messager et plans.",
       "Drones an age old. Break the wreck open: Messenger upgrades and plans."), icon=sb('messenger_wreck')),
    q('act_ciel_faune', 'act_ciel_lune', 'p', [it('regolith_fleece', 4), it('umbral_essence', 2)], ('Habitants lunaires', 'Lunar Fauna'),
      ("Le brouteur de régolithe donne sa toison ; le **rôdeur d'ombre**, qui chasse la nuit, son essence.",
       "The regolith grazer gives fleece; the **umbral stalker**, which hunts at night, gives its essence.")),
    q('act_ciel_meteores', 'act_ciel_lune', 'n', it('raw_fusionite', 64), ('Le plein de Fusionite', 'Fusionite Rush'),
      ("Minerai au fond des cratères, et **pluies de météores** annoncées à l'avance : abrite-toi, puis ramasse les météorites. Le minerai pris avec Toucher de soie rend plus au broyeur Create, et le double à l'enrichisseur Mekanism.",
       "Ore in crater bottoms, and announced **meteor showers**: take cover, then collect the meteorites. Silk-touched ore yields more in Create crushing wheels, and double in a Mekanism enrichment chamber.")),
    q('act_ciel_orbite', 'act_ciel_lune', 'n', ('dimension', sb('skyzer_moon_orbit')), ('En orbite', 'In Orbit'),
      ("Rejoins l'orbite de la Lune skyzéenne. Une **station** s'y construit avec des blindages de Fusion, de la calorite, de l'ostrum et de la Fusionite raffinée.",
       "Reach orbit around the Skyzer Moon. A **station** can be built there with Fusion plating, calorite, ostrum and refined Fusionite."),
      icon=sb('fusion_glass')),
    q('act_ciel_tenue', 'act_ciel_masque', 'g', [it('fusion_suit_helmet'), it('fusion_suit_chest'), it('fusion_suit_legs'), it('fusion_suit_boots')],
      ('Tenue de Fusion', 'Fusion Suit'),
      ("Au Noyau : chaque pièce de la combinaison de netherite avec des alliages stellaires et des blindages. **Vol plané**, sauts propulsés, réserve d'oxygène et grand froid bravé : faite pour les îles.",
       "In the Core: each netherite suit piece with stellar alloy and plating. **Gliding**, boosted jumps, an oxygen reserve and cold resistance: made for the islands.")),
]

GRID_CIEL = '''
.       parachute   .           .      .          .
masque  bouteille   thermique   .      .          avantposte
.       .           propulseur  .      .          epave
.       cryo        fusee       lune   .          faune
.       tenue       .           .      .          meteores
.       .           .           .      .          orbite
'''

# --- Acte III : la Cité Figée -----------------------------------------------------------------------------------

CITE = [
    q('act_cite_arrivee', '', 'g', ('dimension', sb('frozen_city')), ('La Cité Figée', 'The Frozen City'),
      ("La planète du système Skyzer : des îles suspendues dans le vide, figées depuis la Rupture. Fusée de rang 5, Équipement spatial complet. **Tomber, c'est mourir** ; ton corps revient sur le dernier sol sûr.",
       "The planet of the Skyzer system: islands hanging in the void, frozen since the Rupture. Tier 5 rocket and full Space Equipment. **Falling kills**; your body returns to the last safe ground."),
      icon=sb('eternal_frost')),
    q('act_cite_givre', 'act_cite_arrivee', 'p', it('eternal_frost_shard', 16), ('Le givre éternel', 'Eternal Frost'),
      ("Casse le givre, affronte les Raies du vide et les Sentinelles d'élite. Il sert à la Perle d'apnée, aux blocs skyzéens et aux améliorations ultimes.",
       "Break the frost, fight void rays and elite Sentinels. It goes into the Breath Pearl, Skyzer blocks and ultimate upgrades.")),
    q('act_cite_memoire', 'act_cite_arrivee', 'p', it('memory_crystal', 8), ('Cristaux de mémoire', 'Memory Crystals'),
      ("Ils poussent dans les îles ; les Échos des tempêtes en laissent aussi. Ce que la Cité se rappelle.",
       "They grow on the islands; storm Echoes drop them too. What the City remembers.")),
    q('act_cite_ruines', 'act_cite_arrivee', 'p', ('structure', sb('city_ruins')), ('Quartiers effondrés', 'Collapsed Wards'),
      ("Des maisons brisées dans les quartiers et les jardins figés : coffres, Fusionite raffinée et pages de la Cité.",
       "Broken houses in the collapsed quarters and frozen gardens: chests, refined Fusionite and City pages."), icon=sb('cracked_skyzer_bricks')),
    q('act_cite_elites', 'act_cite_ruines', 'p', kill('elite_sentinel', 5), ("Sentinelles d'élite", 'Elite Sentinels'),
      ("Elles veillent toujours sur la Cité, et laissent parfois de la Fusionite raffinée : de quoi allumer les ponts.",
       "They still watch over the City, and sometimes drop refined Fusionite: enough to light bridges."), icon=sb('city_lamp')),
    q('act_cite_quartier', 'act_cite_arrivee', 'n', ('event', 'city_quarter', 1), ('Rallumer un quartier', 'Light a Quarter'),
      ("Quatre phares : l'énigme du **Marché**, les étoiles de l'**Observatoire**, les trois vagues de l'**Atelier**, la Gardienne du givre des **Jardins**. Allume un pont d'un clic droit sur son ancre, Fusionite raffinée ou Sève en main.",
       "Four beacons: the **Market** riddle, the **Observatory** stars, the **Workshop**'s three waves, the Frost Warden of the **Gardens**. Light a bridge by right-clicking its anchor with refined Fusionite or Sap."),
      icon=sb('quarter_beacon')),
    q('act_cite_quatre', 'act_cite_quartier', 'g', ('event', 'city_quarter', 4), ('Les quatre quartiers', 'All Four Quarters'),
      ("Réussis les quatre : l'autel du Palais t'appelle alors. Ta progression est la tienne, personne ne te la prend.",
       "Complete all four: the Palace altar will then answer you. Your progress is yours alone."),
      icon=sb('city_lamp')),
    q('act_cite_echo', 'act_cite_quatre', 'f', ('event', 'city_boss', 1), ("L'Écho de la Rupture", 'Echo of the Rupture'),
      ("L'entité née de la Rupture, au Palais. Équipe de combat complète et amis. La première victoire donne la **Couronne de l'Écho** et **clôt les Chroniques** ; le butin complet revient chaque jour.",
       "The being born of the Rupture, in the Palace. Full combat gear and friends. The first victory grants the **Echo Crown** and **closes the Chronicles**; full loot returns daily."),
      icon=sb('rupture_altar')),
    q('act_cite_couronne', 'act_cite_echo', 'p', it('echo_crown'), ("La Couronne", 'Echo Crown'),
      ("Porte-la : plus de vie, et le Wither ne t'atteint plus. Le **sanctuaire** du Palais s'ouvre aussi à toi.",
       "Wear it: more health, and Wither no longer touches you. The Palace **sanctum** also opens to you.")),
    q('act_cite_ultimes', 'act_cite_givre act_cite_memoire', 'n', [it('messenger_upgrade_speed_ultimate'), it('messenger_upgrade_cargo_ultimate')],
      ('Messagers ultimes', 'Ultimate Messengers'),
      ("Au Noyau de Fusion, avec les trois Cœurs : amélioration III, alliage stellaire, givre et cristal de mémoire. Le saut dimensionnel ultime suit le même chemin.",
       "In the Fusion Core, with the three Hearts: a level III upgrade, stellar alloy, frost and a memory crystal. The ultimate dimensional jump follows the same path.")),
]

GRID_CITE = '''
.        givre     ultimes  .      .
.        memoire   .        .      .
arrivee  quartier  quatre   echo   couronne
.        ruines    elites   .      .
'''


def lie(quests, ident, *prereqs):
    """Prérequis venus d'autres familles (aucun trait dessiné) : la recette les demande vraiment."""
    for quest_ in quests:
        if quest_['id'] == ident:
            quest_['after'] = quest_['after'] + list(prereqs)
            return
    raise SystemExit(f'actes : quête absente {ident}')


lie(SEVE, 'act_seve_relais', 'cr_toles')

lie(ENGRENAGE, 'act_eng_vitesse', 'cr_crafteur', 'cr_precision')
lie(ENGRENAGE, 'act_eng_soute', 'cr_crafteur', 'cr_laiton')

lie(ENTREPOT, 'act_ent_garage', 'cr_tube', 'cr_carter_laiton')
lie(ENTREPOT, 'act_ent_hub', 'cr_tube', 'cr_carter_laiton')

lie(FUSION, 'act_fus_carcasse', 'cr_laiton')
lie(FUSION, 'act_fus_noyau', 'mag_diamant', 'cr_precision')
lie(FUSION, 'act_fus_ports', 'mag_diffuseur')
lie(FUSION, 'act_fus_alliage', 'mag_manaacier')
lie(FUSION, 'act_fus_stellaire', 'mag_terrasteel', 'exp_calorite', 'act_seve_coeur', 'act_eng_coeur')
lie(FUSION, 'act_fus_moteur', 'cr_precision')

lie(CIEL, 'act_ciel_fusee', 'exp_etabli', 'exp_nez', 'act_fus_blindage', 'act_fus_moteur', 'act_fus_reservoir')
lie(CIEL, 'act_ciel_tenue', 'exp_combinether', 'act_fus_blindage')
lie(CITE, 'act_cite_ultimes', 'act_eng_vitesse3', 'act_eng_soute3', 'act_fus_stellaire')

CHAPTERS = [
    chapter('actes_seve', 1, sb('sap_crystal'), ("L'Éveil de la Sève", 'The Sap Awakens'),
            ('La Sève, les Sanctuaires et leur Gardien.', 'Sap, the Sanctuaries and their Guardian.'),
            SEVE, GRID_SEVE, 'act_seve_', group='acte_1'),
    chapter('actes_engrenage', 1, sb('gear_heart'), ("Les Ateliers", 'The Workshops'),
            ('Forgeaxe et les Messagers.', 'Forgeaxe and the Messengers.'),
            ENGRENAGE, GRID_ENGRENAGE, 'act_eng_', group='acte_2'),
    chapter('actes_entrepot', 2, sb('warehouse_hub'), ("L'Entrepôt", 'The Warehouse'),
            ('Des robots rangent et fabriquent pour toi.', 'Robots that store and craft for you.'),
            ENTREPOT, GRID_ENTREPOT, 'act_ent_', group='acte_2'),
    chapter('actes_fusion', 1, sb('fusion_core'), ('La Fusion', 'Fusion'),
            ('Astréon et le réacteur de Fusion.', 'Astreon and the Fusion reactor.'),
            FUSION, GRID_FUSION, 'act_fus_', group='acte_3'),
    chapter('actes_ciel', 2, sb('tier_5_rocket'), ('Le ciel annelé', 'The Ringed Sky'),
            ("De l'équipement spatial à la Lune skyzéenne.", 'From space gear to the Skyzer Moon.'),
            CIEL, GRID_CIEL, 'act_ciel_', group='acte_3'),
    chapter('actes_cite', 3, sb('eternal_frost'), ('La Cité Figée', 'The Frozen City'),
            ('Les quartiers, puis l’Écho de la Rupture.', 'The quarters, then the Echo of the Rupture.'),
            CITE, GRID_CITE, 'act_cite_', group='acte_3'),
]
