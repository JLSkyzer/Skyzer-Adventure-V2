from fiche import chapter, quest


def q(id, after, tier, goals, *args, **kw):
    if isinstance(goals, str):
        goals = it(goals)
    return quest(id, after, tier, goals, *args, **kw)


def it(name, n=1):
    return ('item', name, n)


def adv(name):
    return ('advancement', name)


B = 'bibliocraft:'
D = 'malisisdoorsreborn:'
F = 'fracturepoint:'
P = 'packengine:fracturepoint_'
H = 'justhammers:'
W = 'webdisplays:'
T = 'torchmaster:'
V = 'morevillagers:'
C = 'chisel_chipped_integration:'

SOURCES = [
    # Variantes du ciseau : établis Chipped (recettes par étiquettes, format que le contrôle ne lit pas ; les recettes
    # de tailleur de pierre du mod sont coupées quand Chipped est présent)
    C + 'factory_circuit', C + 'laboratory_screen', C + 'technical_gears', 
       C + 'tyrian_platform', C + 'metal_iron_bolted', C + 'gem_diamond_tiles',
    # Équipement Fracture Point : recettes du banc balistique rangées dans assets/fracturepoint/packengine/
    # (chargées par PackEngine, visibles dans dumpcontent/fracturepoint/recipe.json)
    P + 'iz_helmet_forest', P + 'iz_chestplate_forest', P + 'iz_backpack_forest',
    P + 'ratnik_pmk-4', P + 'gas_filter', F + 'nvg_goggles', F + 'thermal_goggles',
]

# ---------------------------------------------------------------- BiblioCraft : les archives
RAYONS = [
    q('dv_rayons', '', 'p', ('check',), ('Les archives', 'The Archives'),
      ("Les scribes des Comptoirs rangeaient, écrivaient et comptaient les heures. **BiblioCraft** reprend leurs meubles, presque tous faits de planches et de dalles.",
       "The Counter scribes shelved, wrote and kept the hours. **BiblioCraft** brings back their furniture, mostly made of planks and slabs."),
      icon=B + 'oak_bookcase'),
    q('dv_bibliotheque', 'dv_rayons', 'n', B + 'oak_bookcase', ('La bibliothèque', 'Bookcase'),
      ("Six planches et trois dalles. Contrairement à la bibliothèque vanilla, elle **garde** les livres que tu y poses et les montre sur ses rayons.",
       "Six planks and three slabs. Unlike the vanilla one, it **keeps** the books you put in and shows them on its shelves.")),
    q('dv_etagere', 'dv_rayons', 'p', B + 'oak_shelf', ("L'étagère", 'Shelf'),
      ("Des dalles et une planche : les objets posés dessus restent visibles, Il existe aussi des rayons à potions, des râteliers à outils, des porte-disques et un bocal à cookies.",
       "Slabs and a plank: items placed on it stay visible, There are also potion shelves, tool racks, disc racks and a cookie jar.")),
    q('dv_livre_redstone', 'dv_bibliotheque', 'p', B + 'redstone_book', ('Le livre de redstone', 'Redstone Book'),
      ("Un livre et une torche de redstone. Rangé dans une bibliothèque, il change le signal lu par un **comparateur** selon sa case : la porte secrète des scribes.",
       "A book and a redstone torch. Placed in a bookcase, it changes the **comparator** signal according to its slot: the scribes' secret door.")),
    q('dv_etiquette', 'dv_bibliotheque', 'p', B + 'oak_label', ("L'étiquette", 'Label'),
      ("Six dalles. Fixe-la près d'un coffre et glisse-y des objets : on lit le contenu sans ouvrir.",
       "Six slabs. Put it by a chest and slot items in: read the contents without opening.")),
    q('dv_catalogue', 'dv_etiquette', 'n', B + 'stockroom_catalog', ('Le catalogue', 'Stockroom Catalog'),
      ("Papier, teinture verte et un livre. Clic droit sur chaque coffre à inscrire, puis ouvre-le : tu **cherches un objet** et il te dit dans quel coffre il dort, et à quelle distance.",
       "Paper, green dye and a book. Right-click each chest to register it, then open it: **search an item** and it tells you which chest holds it and how far.")),
    q('dv_cadenas', 'dv_catalogue', 'p', B + 'lock_and_key', ('Le cadenas', 'Lock and Key'),
      ("De l'or forgé. Nomme-le à l'**enclume**, puis clic droit sur un coffre : seul celui qui tient la clé de ce nom pourra l'ouvrir. Garde-la bien.",
       "Forged gold. Name it at an **anvil**, then right-click a chest: only someone holding the key with that name can open it. Keep it safe.")),
    q('dv_machine', 'dv_rayons', 'p', B + 'typewriter', ('La machine à écrire', 'Typewriter'),
      ("Deux blocs de fer, deux lingots, du papier, une teinture noire et trois terres cuites. Mets-y du **papier**, puis tape.",
       "Two iron blocks, two ingots, paper, black dye and three terracotta. Feed it **paper**, then type.")),
    q('dv_imprimante', 'dv_machine', 'g', B + 'printing_table', ("La presse à livres", 'Printing Table'),
      ("Cuivre, planches, deux blocs de fer et redstone. Elle **copie** un livre, en **fusionne** deux, ou **relie** tes pages avec du cuir.",
       "Copper, planks, two iron blocks and redstone. It **clones** a book, **merges** two, or **binds** your pages with leather.")),
    q('dv_copie_enchant', 'dv_imprimante', 'n', ('check',), ('Copier un enchantement', 'Clone Enchantments'),
      ("Donne à la presse de l'**expérience**, pose un livre enchanté comme modèle et un livre vierge : elle le recopie. Les enchantements au trésor coûtent double.",
       "Give the press **experience**, set an enchanted book as the template plus a blank book: it makes a copy. Treasure enchantments cost double."),
      icon='minecraft:enchanted_book'),
    q('dv_horloge', 'dv_rayons', 'p', B + 'oak_fancy_clock', ("L'horloge", 'Fancy Clock'),
      ("Dalles, horloge, bâton et cuivre. Programme des **déclencheurs** à l'heure voulue : un signal de redstone ou un carillon.",
       "Slabs, a clock, a stick and copper. Set **triggers** at chosen times: a redstone signal or a chime.")),
    q('dv_etabli_auto', 'dv_horloge', 'n', B + 'oak_fancy_crafter', ("L'établi automatique", 'Fancy Crafter'),
      ("Établi, plume, encre, verre et planches. Réglé sur une recette, il la fabrique sur signal de redstone : branche-le sur l'horloge.",
       "Crafting table, feather, ink, glass and planks. Set a recipe and it crafts on a redstone signal: wire it to the clock.")),
]
GRID_RAYONS = '''
. . livre_redstone
. bibliotheque etiquette catalogue cadenas
. etagere
rayons
. machine imprimante copie_enchant
. horloge etabli_auto
'''

# ---------------------------------------------------------------- BiblioCraft : la maison
SALON = [
    q('dv_salon', '', 'p', ('check',), ('La maison du scribe', "The Scribe's Home"),
      ("Meubler, éclairer, exposer et mesurer : le reste des créations de BiblioCraft.",
       'Furnish, light, display and measure: the rest of BiblioCraft.'), icon=B + 'white_oak_seat'),
    q('dv_table', 'dv_salon', 'p', B + 'oak_table', ('La table', 'Table'),
      ("Planches et dalles. Les tables voisines se raccordent, et un **tapis** posé dessus fait la nappe.",
       "Planks and slabs. Neighbouring tables connect, and a **carpet** makes a tablecloth.")),
    q('dv_siege', 'dv_salon', 'p', B + 'white_oak_seat', ('Le siège', 'Seat'),
      ("Laine, dalles et bâtons. Clic droit pour t'asseoir. La laine donne la couleur, les dalles l'essence du bois.",
       "Wool, slabs and sticks. Right-click to sit. Wool sets the colour, slabs the wood.")),
    q('dv_lampe', 'dv_salon', 'p', B + 'fancy_iron_lamp', ('La lampe de bureau', 'Fancy Lamp'),
      ("Fer, verre et pierre lumineuse. Avec un verre teinté à la place, la lampe prend sa couleur.",
       "Iron, glass and glowstone. Use stained glass instead and the lamp takes its colour.")),
    q('dv_vitrine', 'dv_salon', 'p', B + 'white_oak_display_case', ('La vitrine', 'Display Case'),
      ("Dalles, vitre et laine. Elle s'ouvre pour recevoir un objet rare et le montre sous verre.",
       "Slabs, glass and wool. Open it, set a rare item inside and show it under glass.")),
    q('dv_assiette', 'dv_table', 'p', B + 'dinner_plate', ("L'assiette", 'Dinner Plate'),
      ("Trois dalles de quartz lisse. Sers-y un plat sur la table : on peut le manger directement.",
       "Three smooth quartz slabs. Serve food on it: you can eat straight from the plate.")),
    q('dv_dossier', 'dv_siege', 'p', B + 'white_oak_small_seat_back', ('Le dossier', 'Seat Back'),
      ("Une dalle et de la laine, à poser sur le siège. Il en existe de plus hauts et de plus ouvragés.",
       "A slab and wool, to fit on the seat. Taller and fancier ones exist.")),
    q('dv_lanterne_or', 'dv_lampe', 'p', B + 'fancy_gold_lantern', ('La lanterne dorée', 'Gold Lantern'),
      ("Quatre lingots d'or, quatre vitres et une bougie : la lanterne des salons riches.",
       "Four gold ingots, four panes and a candle: the lantern of wealthy halls.")),
    q('dv_mannequin', 'dv_vitrine', 'p', B + 'iron_fancy_armor_stand', ("Le porte-armure", 'Armor Stand'),
      ("Fer et dalles de pierre lisse. On l'habille par son menu : tes armures exposées proprement.",
       "Iron and smooth stone slabs. Dress it through its menu: your armors, neatly shown.")),
    q('dv_socle', 'dv_mannequin', 'p', B + 'sword_pedestal', ("Le socle d'épée", 'Sword Pedestal'),
      ("Dalles de pierre et laine noire. Plante ta plus belle lame ; il se teint à la couleur de ton choix.",
       "Stone slabs and black wool. Plant your finest blade; dye it any colour.")),
    q('dv_metre', 'dv_salon', 'p', B + 'tape_measure', ('Le mètre ruban', 'Tape Measure'),
      ("Une bobine (ficelle et teinture jaune) et quatre fers. Clique deux blocs : il donne la distance. Le fil à plomb, lui, mesure les hauteurs.",
       "A reel (string and yellow dye) and four iron. Click two blocks: it gives the distance. The plumb line measures heights.")),
]
GRID_SALON = '''
. table assiette
. siege dossier
salon lampe lanterne_or
. vitrine mannequin socle
. metre
'''

# ---------------------------------------------------------------- MalisisDoors
PORTES = [
    q('dv_portes', '', 'p', ('check',), ('De vraies portes', 'Real Doors'),
      ("**MalisisDoors** anime les portes : elles coulissent, se replient ou montent. Beaucoup n'obéissent qu'à la **redstone** : lis leur info-bulle.",
       "**MalisisDoors** animates doors: they slide, fold or lift. Many only answer to **redstone**: read their tooltip."),
      icon=D + 'saloon_door'),
    q('dv_porte_saloon', 'dv_portes', 'p', D + 'saloon_door', ('La porte de saloon', 'Saloon Door'),
      ("Planches et bâtons. Ses battants s'ouvrent quand on approche : parfaite pour la taverne.",
       "Planks and sticks. It swings open as you approach: perfect for the tavern.")),
    q('dv_porte_coulisse', 'dv_portes', 'n', D + 'wood_sliding_door', ('La porte vitrée', 'Sliding Glass Door'),
      ("Planches et verre : une porte de bois à panneau vitré qui coulisse.",
       "Planks and glass: a wooden glazed door that slides.")),
    q('dv_porte_double', 'dv_portes', 'p', D + 'large_oak_double_door', ('Le grand portail', 'Large Double Door'),
      ("Quatre portes de chêne donnent une immense porte à deux battants. L'entrée d'un hall.",
       "Four oak doors make a huge double door. The entrance of a great hall.")),
    q('dv_porte_metal', 'dv_porte_coulisse', 'p', D + 'iron_sliding_door', ('La vitrée en fer', 'Iron Sliding Door'),
      ("Fer et verre. Elle ne s'ouvre qu'à la **redstone** : prévois une plaque ou un levier.",
       "Iron and glass. Only **redstone** opens it: plan a plate or a lever.")),
    q('dv_garage', 'dv_porte_coulisse', 'n', it(D + 'oak_garage_door', 3), ('La porte de garage', 'Garage Door'),
      ("Planches et verre. De grands panneaux repliables, à la redstone, assez larges pour un véhicule.",
       "Planks and glass. Big folding panels, redstone-driven, wide enough for a vehicle.")),
    q('dv_porte_atelier', 'dv_porte_double', 'g', D + 'door_factory', ("La fabrique à portes", 'Door Factory'),
      ("Fer, porte en fer, redstone et piston. Choisis le cadre, les matériaux, le **mouvement**, le son, la fermeture automatique ou un digicode : ta porte unique.",
       "Iron, an iron door, redstone and a piston. Pick frame, materials, **movement**, sound, auto-close or a code: your own door.")),
    q('dv_tournevis', 'dv_porte_metal', 'p', D + 'hbm_screwdriver', ('Le tournevis sonique', 'Sonic Screwdriver'),
      ("Fer et lapis. Accroupi, clic droit sur une porte compatible pour changer son **apparence** ou son comportement redstone.",
       "Iron and lapis. Sneak and right-click a compatible door to change its **skin** or redstone behaviour.")),
    q('dv_porte_hitech', 'dv_tournevis', 'p', D + 'hitech_door', ('La porte high-tech', 'Hi-Tech Door'),
      ("Quatre ors et deux portes vitrées en fer. Plusieurs habillages au choix du tournevis.",
       "Four gold and two iron sliding doors. Several skins, chosen with the screwdriver.")),
    q('dv_clavier_code', 'dv_portes', 'p', D + 'access_keypad', ('Le digicode', 'Keypad'),
      ("Fer, cuivre, redstone et quartz. Seul son propriétaire le configure : un code à **quatre chiffres** ouvre la porte reliée.",
       "Iron, copper, redstone and quartz. Only its owner can set it: a **four-digit** code opens the wired door.")),
    q('dv_lecteur', 'dv_clavier_code', 'p', D + 'access_card_reader', ('Le lecteur de cartes', 'Card Reader'),
      ("Fer, cuivre et redstone. Au tournevis sonique, choisis le niveau exigé, exact ou « au moins ».",
       "Iron, copper and redstone. With the sonic screwdriver, pick the required level, exact or 'or higher'.")),
    q('dv_carte', 'dv_lecteur', 'p', D + 'access_card_01', ("La carte d'accès", 'Access Card'),
      ("Cuivre, redstone et teinture verte : le niveau 1. Les niveaux montent jusqu'à 5 pour ton équipage.",
       "Copper, redstone and green dye: level 1. Levels go up to 5 for your crew.")),
    q('dv_porte_secure', 'dv_portes', 'p', it(D + 'white_security_door', 3), ('La porte de sécurité', 'Security Door'),
      ("Fer, vitre et teinture blanche. Une porte renforcée à mettre derrière le digicode.",
       "Iron, a pane and white dye. A reinforced door to put behind the keypad.")),
    q('dv_porte_coffre', 'dv_porte_secure', 'n', D + 'hbm_vault_door', ('La porte de coffre', 'Vault Door'),
      ("Blocs de fer et de redstone, pistons et un lingot de netherite. La porte ronde des grands abris, avec plusieurs numéros au choix du tournevis.",
       "Iron and redstone blocks, pistons and a netherite ingot. The round door of great shelters, with several numbers via the screwdriver.")),
    q('dv_panneau_champ', 'dv_portes', 'n', it(D + 'forcefield_panel', 2), ('Champs de force', 'Forcefields'),
      ("Vitre, redstone et lapis. Deux panneaux font une porte d'énergie ; le **relieur de champ** étend le champ entre deux panneaux posés.",
       "Glass pane, redstone and lapis. Two panels make an energy door; the **forcefield linker** stretches a field between two placed panels.")),
]
GRID_PORTES = '''
. porte_coulisse porte_metal tournevis porte_hitech
. . garage
. porte_saloon
portes porte_double porte_atelier
. clavier_code lecteur carte
. porte_secure porte_coffre
. panneau_champ
'''

# ---------------------------------------------------------------- Chisel pour Chipped
CISEAU = [
    q('dv_chisel', '', 'n', 'chipped:tinkering_table', ('Les motifs retrouvés', 'Lost Patterns'),
      ("Les blocs de l'ancien mod **Chisel** reviennent dans les établis Chipped. La **table de bricolage** taille les familles usine, laboratoire, technique et futuriste.",
       "Blocks from the old **Chisel** mod return in the Chipped benches. The **tinkering table** carves the factory, laboratory, technical and futura families.")),
    q('dv_usine', 'dv_chisel', 'p', it(C + 'factory_dotted_rusty_plate', 24), ("La tôle d'usine", 'Factory Block'),
      ("Quatre pierres et quatre fers en anneau : 24 plaques rouillées.", "Four stone and four iron in a ring: 24 rusty plates.")),
    q('dv_labo', 'dv_chisel', 'p', it(C + 'laboratory_white_panel', 24), ('Le panneau de labo', 'Lab Panel'),
      ("Huit pierres autour d'un quartz.", "Eight stone around a quartz.")),
    q('dv_technique', 'dv_chisel', 'p', it(C + 'technical_caution_framed_plates', 24), ('La tôle technique', 'Technical Block'),
      ("Pierres et redstone alternées : bandes de danger.", "Alternate stone and redstone: hazard stripes.")),
    q('dv_futur', 'dv_chisel', 'p', it(C + 'futura_gray_screen', 8), ("L'écran futuriste", 'Futura Screen'),
      ("Huit pierres autour d'une poudre de redstone.", "Eight stone around redstone dust.")),
    q('dv_usine_motif', 'dv_usine', 'p', it(C + 'factory_circuit', 16), ('Les circuits', 'Circuit Plates'),
      ("À la table de bricolage, transforme tes plaques en **circuits**.", "At the tinkering table, turn plates into **circuits**.")),
    q('dv_labo_motif', 'dv_labo', 'p', it(C + 'laboratory_screen', 16), ('Les écrans de labo', 'Lab Screens'),
      ("La table de bricolage allume des écrans dans les murs.", "The tinkering table lights screens into your walls.")),
    q('dv_technique_motif', 'dv_technique', 'n', it(C + 'technical_gears', 16), ('Le mur à rouages', 'Gear Wall'),
      ("Des rouages dans la façade, en hommage au Règne de l'Engrenage.", "Cogs in the wall, a nod to the Reign of the Gear.")),
    q('dv_metal_motif', 'dv_chisel', 'p', it(C + 'metal_iron_bolted', 8), ('Le fer boulonné', 'Bolted Iron'),
      ("Les blocs de **métal** et de **gemme** se déclinent à la paillasse d'alchimie de Chipped : le fer boulonné, par exemple.",
       "**Metal** and **gem** blocks get variants at Chipped's alchemy bench: bolted iron, for instance.")),
    q('dv_gemme_motif', 'dv_metal_motif', 'n', it(C + 'gem_diamond_tiles', 4), ('Le carrelage de diamant', 'Diamond Tiles'),
      ("Le luxe absolu : un sol de diamant. Il se reconvertit en gemmes à l'établi.",
       "Ultimate luxury: a diamond floor. It converts back into gems at the crafting table.")),
]
GRID_CISEAU = '''
. usine usine_motif
. labo labo_motif
chisel technique technique_motif
. futur
. metal_motif gemme_motif
'''

# ---------------------------------------------------------------- Fracture Point
TACTIQUE = [
    q('dv_presse', '', 'n', F + 'industrial_press', ('La presse industrielle', 'Industrial Press'),
      ("Fer, piston, pierre lisse, fourneau et redstone. La première machine de **Fracture Point** : elle brûle du combustible comme un four.",
       "Iron, a piston, smooth stone, a furnace and redstone. The first **Fracture Point** machine: it burns fuel like a furnace.")),
    q('dv_fibre', 'dv_presse', 'p', it(F + 'raw_fiber', 8), ('La fibre brute', 'Raw Fiber'),
      ("Trois ficelles à l'établi donnent deux fibres.", "Three string in a crafting grid give two fibers.")),
    q('dv_resine', 'dv_presse', 'p', it(F + 'resin', 8), ('La résine', 'Resin'),
      ("À la presse : une boule de slime et du charbon. Elle lie presque tout.",
       "At the press: a slime ball and coal. It binds nearly everything.")),
    q('dv_melange_acier', 'dv_presse', 'p', it(F + 'steel_blend', 10), ("Le mélange d'acier", 'Steel Blend'),
      ("Fer et charbon passés sous la presse.", "Iron and coal run through the press.")),
    q('dv_kevlar', 'dv_fibre dv_resine', 'n', it(F + 'woven_kevlar', 12), ('Le kevlar tissé', 'Woven Kevlar'),
      ("Deux fibres et une résine donnent la fibre de **kevlar** ; un second passage la tisse.",
       "Two fibers and resin make **kevlar** fiber; a second pass weaves it.")),
    q('dv_polymere', 'dv_resine', 'p', it(F + 'polymer_compound', 4), ('Le polymère', 'Polymer'),
      ("Résine et charbon à la presse. Il entre dans les casques et les optiques.",
       "Resin and coal at the press. Used in helmets and optics.")),
    q('dv_plaque_acier', 'dv_melange_acier', 'p', it(F + 'steel_plate', 10), ("La tôle d'acier", 'Steel Plate'),
      ("Le mélange d'acier pressé une seconde fois.", "Steel blend pressed a second time.")),
    q('dv_banc', 'dv_kevlar dv_plaque_acier', 'g', F + 'ballistics_bench', ('Le banc balistique', 'Ballistics Bench'),
      ("Tôles d'acier, kevlar tissé, établi, fer et redstone. Ici se fabriquent et se **règlent** les équipements : plaques, optiques, écussons.",
       "Steel plates, woven kevlar, a crafting table, iron and redstone. Gear is built and **fitted** here: plates, optics, patches.")),
    q('dv_casque', 'dv_banc', 'n', P + 'iz_helmet_forest', ('Le casque IZ', 'IZ Helmet'),
      ("Fer, kevlar, polymère et teintures. Ce casque peut recevoir des **jumelles de vision** et leur batterie.",
       "Iron, kevlar, polymer and dyes. This helmet takes **night vision goggles** and their battery.")),
    q('dv_gilet', 'dv_banc', 'n', P + 'iz_chestplate_forest', ('Le porte-plaques', 'Plate Carrier'),
      ("Acier, kevlar et composite. Il a des poches et deux logements : **plaque avant** et **plaque arrière**.",
       "Steel, kevlar and composite. Pockets and two slots: **front** and **back plate**.")),
    q('dv_masque', 'dv_banc', 'p', P + 'ratnik_pmk-4', ('Le masque à gaz', 'Gas Mask'),
      ("Kevlar, fibre, verre et teintures (la **cagoule** est sa petite sœur). Il lui faut des filtres. Une vitre brisée se remplace avec un verre de rechange.",
       "Kevlar, fiber, glass and dyes (the **balaclava** is its little sister). It needs filters. A broken lens is replaced with a spare."),
      # icône : le contrôle refuse le tiret de l identifiant du masque
      icon=F + 'spare_lens'),
    q('dv_sac', 'dv_banc', 'p', P + 'iz_backpack_forest', ('Le sac IZ', 'IZ Backpack'),
      ("Cuir, kevlar, résine et teintures. Neuf cases de plus ; des améliorations en ouvrent jusqu'à 54.",
       "Leather, kevlar, resin and dyes. Nine extra slots; upgrades raise it to 54.")),
    q('dv_vision', 'dv_casque', 'n', F + 'nvg_goggles', ('La vision nocturne', 'Night Vision'),
      ("Verre, quartz, cuivre, redstone, fer et résine. Fixe-les au casque avec une **batterie** (cuivre, redstone, charbon), rechargée au banc avec un bloc de redstone.",
       "Glass, quartz, copper, redstone, iron and resin. Fit them to the helmet with a **battery** (copper, redstone, coal), recharged at the bench with a redstone block.")),
    q('dv_plaque_blindee', 'dv_gilet', 'n', it(P + 'steel_plate_level_iii', 2), ("Les plaques d'acier", 'Steel Plates'),
      ("Quatre tôles par plaque, niveau III. Clic droit gilet porté. Lourdes : elles te ralentissent, et s'usent sous les tirs.",
       "Four plates each, level III. Right-click while wearing the carrier. Heavy: they slow you and wear out under fire.")),
    q('dv_filtre', 'dv_masque', 'p', it(P + 'gas_filter', 2), ('Les filtres', 'Gas Filters'),
      ("Charbon de bois, papier, fer et ficelle. Il ne s'use que lorsqu'il arrête quelque chose.",
       "Charcoal, paper, iron and string. It only wears while actually stopping something.")),
    q('dv_thermique', 'dv_vision', 'g', F + 'thermal_goggles', ('La vision thermique', 'Thermal Vision'),
      ("Netherite, diamant, éclat d'écho, or, redstone et composite (céramique, polyéthylène et kevlar à la presse). Le vivant se découpe dans la nuit.",
       "Netherite, diamond, echo shard, gold, redstone and composite (ceramic, polyethylene and kevlar at the press). Living things stand out in the dark.")),
    q('dv_plaque_composite', 'dv_plaque_blindee', 'n', P + 'composite_plate_level_iv', ('La plaque de niveau IV', 'Level IV Plate'),
      ("Composite (céramique, polyéthylène et kevlar à la presse), kevlar et résine : la meilleure protection du banc.",
       "Composite (ceramic, polyethylene and kevlar at the press), kevlar and resin: the best protection the bench makes.")),
]
GRID_TACTIQUE = '''
. fibre kevlar . casque vision thermique
. resine polymere banc gilet plaque_blindee plaque_composite
presse . . . masque filtre
. melange_acier plaque_acier . sac
'''

# ---------------------------------------------------------------- Just Hammers
MARTEAUX = [
    q('dv_diamant', '', 'p', H + 'diamond_hammer', ('Le marteau de diamant', 'Diamond Hammer'),
      ("Trois diamants et trois bâtons : il mine **3×3** d'un coup. Les versions pierre, fer et or ont la même forme et coûtent moins.",
       "Three diamonds and three sticks: it mines **3×3** at once. Stone, iron and gold versions share the shape and cost less.")),
    q('dv_netherite', 'dv_diamant', 'n', H + 'netherite_hammer', ('Le marteau de netherite', 'Netherite Hammer'),
      ("Trois lingots de netherite. C'est aussi l'ingrédient du cœur d'impact : prévois-en un de plus.",
       "Three netherite ingots. It is also the core ingredient of the impact core: plan a spare.")),
    q('dv_coeur_impact', 'dv_netherite', 'g', H + 'impact_core', ("Le cœur d'impact", 'Impact Core'),
      ("Un marteau de netherite, redstone, bloc de fer et bloc d'or. Il donne de la **profondeur** aux marteaux.",
       "A netherite hammer, redstone, an iron block and a gold block. It gives hammers **depth**.")),
    q('dv_impact', 'dv_coeur_impact', 'p', H + 'iron_impact_hammer', ('Le marteau profond', 'Impact Hammer'),
      ("Blocs de fer et cœur d'impact : **3×3×3**. Chaque qualité de marteau a sa version.",
       "Iron blocks and an impact core: **3×3×3**. Every tier has its version.")),
    q('dv_coeur_renforce', 'dv_coeur_impact', 'n', H + 'reinforced_core', ('Le cœur renforcé', 'Reinforced Core'),
      ("Le cœur d'impact entouré de blocs de redstone et d'or.", "The impact core wrapped in redstone and gold blocks.")),
    q('dv_large', 'dv_coeur_renforce', 'p', H + 'iron_reinforced_hammer', ('Le marteau large', 'Reinforced Hammer'),
      ("Blocs de fer et cœur renforcé : **5×5** sur une épaisseur.", "Iron blocks and a reinforced core: **5×5**, one deep.")),
    q('dv_coeur_double', 'dv_coeur_renforce', 'p', H + 'reinforced_impact_core', ("Le cœur lourd", 'Reinforced Impact'),
      ("Cœur renforcé, redstone, diamant et or en blocs. Avec des blocs de fer, il forge un marteau **5×5×3**.",
       "Reinforced core with redstone, diamond and gold blocks. With iron blocks it forges a **5×5×3** hammer.")),
    q('dv_large_profond', 'dv_coeur_double', 'p', H + 'iron_reinforced_impact_hammer', ('Large et profond', 'Wide and Deep'),
      ("Blocs de fer et cœur lourd : **5×5×3**, soixante-quinze blocs d'un coup.",
       "Iron blocks and a reinforced impact core: **5×5×3**, seventy-five blocks a swing.")),
    q('dv_coeur_destruction', 'dv_coeur_double', 'g', H + 'destructor_core', ('Le cœur destructeur', 'Destruction Core'),
      ("Le cœur lourd entre des blocs de diamant et de redstone.", "The reinforced impact core among diamond and redstone blocks.")),
    q('dv_destructeur', 'dv_coeur_destruction', 'f', H + 'netherite_destructor_hammer', ('Le destructeur', 'Destructor'),
      ("La version netherite : **5×5×5**, cent vingt-cinq blocs par coup. Les montagnes s'effacent.",
       "The netherite version: **5×5×5**, a hundred and twenty-five blocks a swing. Mountains vanish.")),
]
GRID_MARTEAUX = '''
diamant netherite coeur_impact impact
. . . coeur_renforce large
. . . . coeur_double large_profond
. . . . . coeur_destruction destructeur
'''

# ---------------------------------------------------------------- WebDisplays et Camera
ECRANS = [
    q('dv_images', '', 'p', ('check',), ('Écrans et images', 'Screens and Images'),
      ("Deux inventions pour garder et montrer : des **écrans** qui affichent le web et un **appareil photo**.",
       'Two inventions to keep and show: **screens** that browse the web and a **camera**.'), icon=W + 'screen'),
    q('dv_retro', 'dv_images', 'p', it(W + 'craftcomp_backlight', 3), ('Le rétroéclairage', 'Backlight'),
      ("Une vitre et de la poudre lumineuse. La brique des écrans de **WebDisplays**.",
       "A glass pane and glowstone dust. The building block of **WebDisplays** screens.")),
    q('dv_ecran', 'dv_retro', 'g', it(W + 'screen', 8), ("L'écran géant", 'Web Screen'),
      ("Vitre, trois teintures et trois rétroéclairages. Monte un mur plat d'au moins **2×2** blocs, allume-le d'un clic droit : il affiche des pages web, jusqu'à 16×16. Le **configurateur** (vitres, torche, diamant) règle résolution et amis.",
       "Pane, three dyes and three backlights. Build a flat wall at least **2×2**, right-click to turn it on: it shows web pages, up to 16×16. The **configurator** (panes, torch, diamond) sets resolution and friends.")),
    q('dv_clavier', 'dv_ecran', 'n', W + 'keyboard', ('Le clavier', 'Keyboard'),
      ("Touches de pierre et composant périphérique. Tout ce que tu tapes passe **en clair** par le serveur : jamais de mot de passe.",
       "Stone keys and a peripheral part. Whatever you type reaches the server **in plain text**: never a password.")),
    q('dv_lien', 'dv_clavier', 'p', W + 'linker', ('Le relieur sans fil', 'Linker'),
      ("Redstone, bâton, perle de l'Ender et bouton. Clic sur l'écran puis sur le clavier : ils sont liés.",
       "Redstone, stick, ender pearl and button. Click the screen, then the keyboard: linked.")),
    q('dv_tablette', 'dv_retro', 'n', W + 'minepad', ('La tablette', 'minePad'),
      ("Vitre, teintures, deux diamants et une pile. Accroupi, clic droit pour l'allumer : le web dans la main.",
       "Pane, dyes, two diamonds and a battery cell. Sneak and right-click to turn on: the web in your hand.")),
    q('dv_casse', 'dv_tablette', 'n', adv('webdisplays:pad_break'), ('Rétro-ingénierie', 'Reverse Engineering'),
      ("Laisse tomber une tablette de **très haut**. En voyant ses entrailles, tu apprends à fabriquer les cartes d'extension. C'est cher, mais c'est la seule voie.",
       "Drop a minePad from **very high**. Seeing its insides teaches you the extension cards. Costly, but the only way."),
      icon=W + 'craftcomp_extcard'),
    q('dv_amelio', 'dv_casse', 'p', W + 'upgrade_redinput', ("L'entrée redstone", 'Redstone Input'),
      ("Carte d'extension, quartz et redstone. Installée sur l'écran, elle lui permet de lire la redstone.",
       "Extension card, quartz and redstone. Installed on a screen, it lets it read redstone.")),
    q('dv_appareil', 'dv_images', 'p', 'camera:camera', ("L'appareil photo", 'Camera'),
      ("Fer, redstone, bouton et vitre. Chaque cliché consomme **un papier** et te rend la photo, avec filtres au choix.",
       "Iron, redstone, button and pane. Each shot uses **one paper** and gives you the picture, with optional filters.")),
    q('dv_cadre', 'dv_appareil', 'p', 'camera:image_frame', ('Le cadre photo', 'Image Frame'),
      ("Bâtons, ficelle et cuir. Accroche tes souvenirs au mur, redimensionne-les.",
       "Sticks, string and leather. Hang your memories on the wall and resize them.")),
    q('dv_album', 'dv_appareil', 'p', 'camera:album', ("L'album", 'Album'),
      ("Ficelle, cuir et papier. Il garde les photos, et se range dans une bibliothèque.",
       "String, leather and paper. It keeps your photos and fits in a bookcase.")),
]
GRID_ECRANS = '''
. . ecran clavier lien
. retro tablette casse amelio
images
. appareil cadre
. . album
'''

# ---------------------------------------------------------------- Lootr et Torchmaster
BUTIN = [
    q('dv_butin', '', 'p', ('check',), ('Le butin des Skyzer', 'Skyzer Loot'),
      ("Dans les ruines et donjons, les coffres sont **personnels** : chacun y trouve sa part (**Lootr**). Inutile de les casser ni de courir avant les autres.",
       "In ruins and dungeons, chests are **personal**: everyone finds their own share (**Lootr**). No need to break them or race others."),
      icon='minecraft:chest'),
    q('dv_coffre1', 'dv_butin', 'p', adv('lootr:1chest'), ('Premier coffre', 'First Chest'),
      ("Trouve un coffre de structure et ouvre-le.", "Find a structure chest and open it."), icon='minecraft:chest'),
    q('dv_tonneau', 'dv_butin', 'p', adv('lootr:1barrel'), ('Premier tonneau', 'First Barrel'),
      ("Certains butins dorment dans des **tonneaux** : villages, épaves, camps.",
       "Some loot sleeps in **barrels**: villages, wrecks, camps."), icon='minecraft:barrel'),
    q('dv_wagon', 'dv_butin', 'p', adv('lootr:1cart'), ('Wagon au trésor', 'Treasure Cart'),
      ("Les mines abandonnées cachent des **wagonnets à coffre**.", "Abandoned mineshafts hide **chest minecarts**."),
      icon='minecraft:chest_minecart'),
    q('dv_coffre10', 'dv_coffre1', 'p', adv('lootr:10loot'), ('Dix trouvailles', 'Ten Finds'),
      ("Dix conteneurs de butin ouverts.", "Ten loot containers opened."), icon='minecraft:map'),
    q('dv_coffre25', 'dv_coffre10', 'n', adv('lootr:25loot'), ('Fouilleur', 'Delver'),
      ("Vingt-cinq. Les grandes structures en cachent des dizaines.", "Twenty-five. Large structures hide dozens."),
      icon='minecraft:compass'),
    q('dv_coffre50', 'dv_coffre25', 'n', adv('lootr:50loot'), ('Pilleur de ruines', 'Ruin Raider'),
      ("Cinquante conteneurs. Les Étoiles elles-mêmes prennent note.", "Fifty containers. Even the Stars take note."),
      icon='minecraft:spyglass'),
    q('dv_megatorche', 'dv_butin', 'g', T + 'megatorch', ('La méga-torche', 'Mega Torch'),
      ("Torches, bûches, diamants et blocs d'or. Elle empêche l'apparition naturelle des monstres jusqu'à **64 blocs** : ta base est tranquille.",
       "Torches, logs, diamonds and gold blocks. It stops natural monster spawns within **64 blocks**: your base is safe.")),
    q('dv_lanterne_feu', 'dv_megatorche', 'p', T + 'feral_flare_lantern', ('La lanterne folle', 'Feral Flare'),
      ("Or, verre et poudre lumineuse. Elle sème des lumières **invisibles** dans les recoins sombres autour d'elle.",
       "Gold, glass and glowstone dust. It scatters **invisible** lights into dark corners around it.")),
    q('dv_perle_gelee', 'dv_lanterne_feu', 'p', T + 'frozen_pearl', ('La perle gelée', 'Frozen Pearl'),
      ("Glace et perle de l'Ender. Elle efface les lumières invisibles quand tu veux les retirer.",
       "Ice and an ender pearl. It removes the invisible lights when you want them gone.")),
]
GRID_BUTIN = '''
. coffre1 coffre10 coffre25 coffre50
butin tonneau
. wagon
. megatorche lanterne_feu perle_gelee
'''

# ---------------------------------------------------------------- More Villagers
METIERS = [
    q('dv_metiers', '', 'p', ('check',), ('Nouveaux métiers', 'New Trades'),
      ("**More Villagers** ajoute des métiers. Pose le poste de travail près d'un villageois sans emploi : il l'adopte.",
       "**More Villagers** adds professions. Place the workstation near a jobless villager and he takes it up."),
      icon=V + 'blueprint_table'),
    q('dv_bois', 'dv_metiers', 'p', V + 'woodworking_table', ('Le forestier', 'Forester'),
      ("Feuilles, planches et bûches : la **table du forestier**.", "Leaves, planks and logs: the **Forester**'s table.")),
    q('dv_jardin', 'dv_metiers', 'p', V + 'gardening_table', ('Le fleuriste', 'Florist'),
      ("Fleurs et planches : la table du **fleuriste**.", "Flowers and planks: the **Florist**'s table.")),
    q('dv_chasse', 'dv_metiers', 'p', V + 'hunting_post', ('Le chasseur', 'Hunter'),
      ("Cuir, flèche et bûches : le poste du **chasseur**.", "Leather, an arrow and logs: the **Hunter**'s post.")),
    q('dv_plans', 'dv_metiers', 'p', V + 'blueprint_table', ("L'ingénieur", 'Engineer'),
      ("Papier, teinture bleue et planches : la table de l'**ingénieur**. Le mineur et l'océanographe ont aussi leur poste.", "Paper, blue dye and planks: the **Engineer**'s table. Miner and Oceanographer have their own too.")),
    q('dv_commerce', 'dv_bois dv_jardin dv_chasse', 'n', adv('morevillagers:first_trade'), ('Premier échange', 'First Trade'),
      ("Conclus un échange avec n'importe quel villageois.", "Make a trade with any villager."), icon='minecraft:emerald'),
    q('dv_nether', 'dv_commerce', 'n', V + 'decayed_workbench', ('Le netherologue', 'Netherologist'),
      ("Briques du Nether et planches biscornues. Il vend notamment une **carte de bastion**.",
       "Nether bricks and warped planks. He sells, among other things, a **bastion map**.")),
    q('dv_end', 'dv_commerce', 'n', V + 'purpur_altar', ("L'enderologue", 'Enderologist'),
      ("Purpur et pierre de l'End. Il vend notamment une **carte de cité de l'End**.",
       "Purpur and end stone. He sells, among other things, an **End City map**.")),
    q('dv_carte_bastion', 'dv_nether', 'g', adv('morevillagers:map_bastion'), ('Carte au trésor', 'Bastion Map'),
      ("Fais monter un netherologue et achète sa carte de bastion, la route des richesses du Nether.",
       "Level up a Netherologist and buy his bastion map, the road to Nether riches."), icon='minecraft:filled_map'),
    q('dv_maitre', 'dv_end', 'f', adv('morevillagers:master_trade'), ('Maître marchand', 'Master Trader'),
      ("Monte un villageois au rang de **maître** à force d'échanges, puis achète-lui quelque chose.",
       "Raise a villager to **Master** through trading, then buy from him."), icon='minecraft:emerald_block'),
]
GRID_METIERS = '''
. bois
. jardin commerce nether carte_bastion
metiers chasse
. plans . end maitre
'''

CHAPTERS = [
    chapter('divers_archives', 40, B + 'oak_bookcase', ('Les archives', 'The Archives'),
            ('Ranger, retrouver, imprimer.', 'Store, find, print.'), RAYONS, GRID_RAYONS, 'dv_', group='construction'),
    chapter('divers_salon', 41, B + 'white_oak_seat', ('La maison meublée', 'Furnished Home'),
            ('S’asseoir, éclairer, exposer.', 'Sit, light, display.'), SALON, GRID_SALON, 'dv_', group='construction'),
    chapter('divers_portes', 42, D + 'saloon_door', ('Portes et accès', 'Doors and Access'),
            ('Des portes qui bougent, et qui se gardent.', 'Doors that move, and that guard.'), PORTES, GRID_PORTES, 'dv_', group='construction'),
    chapter('divers_ciseau', 43, C + 'factory_circuit', ('Les motifs Chisel', 'Chisel Patterns'),
            ('Des textures industrielles.', 'Industrial textures.'), CISEAU, GRID_CISEAU, 'dv_', group='construction'),
    chapter('divers_tactique', 44, F + 'ballistics_bench', ('L’équipement tactique', 'Tactical Loadout'),
            ('Presser, blinder, voir la nuit.', 'Press, armor up, see at night.'), TACTIQUE, GRID_TACTIQUE, 'dv_'),
    chapter('divers_marteaux', 45, H + 'diamond_hammer', ('Les marteaux', 'Hammers'),
            ('Creuser par grands pans.', 'Mine in great slabs.'), MARTEAUX, GRID_MARTEAUX, 'dv_'),
    chapter('divers_ecrans', 46, W + 'screen', ('Écrans et photos', 'Screens and Photos'),
            ('Le web et les souvenirs.', 'The web and memories.'), ECRANS, GRID_ECRANS, 'dv_'),
    chapter('divers_butin', 47, 'minecraft:chest', ('Butin et veilleuses', 'Loot and Wards'),
            ('Fouiller, puis dormir tranquille.', 'Loot, then sleep easy.'), BUTIN, GRID_BUTIN, 'dv_', group='exploration'),
    chapter('divers_metiers', 48, V + 'blueprint_table', ('Nouveaux villageois', 'New Villagers'),
            ('Des métiers de plus.', 'More professions.'), METIERS, GRID_METIERS, 'dv_', group='vie'),
]
