from fiche import chapter, quest as q

# Butin, mobs ou génération du monde : l'outil les croit « produits seulement par recette » (une recette les ressort).
SOURCES = ['minecraft:' + n for n in (
    'oak_log raw_iron raw_copper raw_gold iron_ore copper_ore gold_ore sponge snowball netherite_upgrade_smithing_template'
).split()]


def it(item, n=1):
    return ('item', item if ':' in item else 'minecraft:' + item, n)


def stat(name, value):
    return ('stat', 'minecraft:' + name, value)


def adv(name):
    return ('advancement', 'minecraft:' + name)


def kill(entity, n):
    return ('kill', entity if ':' in entity else 'minecraft:' + entity, n)


def brk(block, n):
    return ('break', 'minecraft:' + block, n)


def km(n):
    return n * 100000


def k(id, tier, goals, fr, en, tfr, ten, icon=None):
    if icon and ':' not in icon:
        icon = 'minecraft:' + icon
    return q('df_' + id, '', tier, goals, (fr, en), (tfr, ten), icon=icon)


def tree(name, order, icon, title, text, root, chains):
    """Une quête d'entrée au milieu, une branche par rangée : les traits ne se croisent pas."""
    mid = len(chains) // 2
    quests, rows = [root], []
    for r, chain in enumerate(chains):
        prev = root['id']
        row = [root['id'][3:] if r == mid else '.']
        for quest in chain:
            quest['after'] = [prev]
            prev = quest['id']
            quests.append(quest)
            row.append(quest['id'][3:])
        rows.append(' '.join(row))
    return chapter('defis_' + name, order, icon, title, text, quests, '\n'.join(rows), 'df_', group='defis')


# ---------------------------------------------------------------- 1. Distances
VOYAGES = tree(
    'voyages', 1, 'minecraft:leather_boots', ('Les grandes distances', 'The Long Roads'),
    ('À pied, à la nage, en selle, dans les airs.', 'On foot, swimming, in the saddle, in the air.'),
    k('depart', 'p', ('check',), 'Le premier pas', 'The First Step',
      "Les messagers des Comptoirs comptaient leurs lieues. Ces défis se mesurent tout seuls : il suffit de vivre, et d'aller loin.",
      "The messengers of the Trading Posts counted their leagues. These challenges measure themselves: just live, and go far.",
      icon='compass'),
    [
        [k('marche', 'p', stat('walk_one_cm', km(5)), 'Cinq kilomètres', 'Five Kilometres',
           "Marche cinq kilomètres.", "Walk five kilometres.", icon='leather_boots'),
         k('marathon', 'n', stat('walk_one_cm', km(42)), 'Le marathon', 'The Marathon',
           "Quarante-deux kilomètres de marche. La distance d'une légende.", "Forty-two kilometres on foot. A legendary distance.", icon='iron_boots'),
         k('pelerin', 'g', stat('walk_one_cm', km(200)), 'Le pèlerin', 'The Pilgrim',
           "Deux cents kilomètres à pied. Tes bottes ont vu plus de pays que la plupart des cartes.", "Two hundred kilometres on foot. Your boots have seen more land than most maps.", icon='golden_boots')],
        [k('course', 'p', stat('sprint_one_cm', km(10)), "À toutes jambes", 'At Full Tilt',
           "Dix kilomètres au pas de course. Garde de quoi manger.", "Ten kilometres sprinting. Keep food handy.", icon='sugar')],
        [k('nage', 'p', stat('swim_one_cm', km(2)), 'Le nageur', 'The Swimmer',
           "Deux kilomètres à la nage.", "Two kilometres of swimming.", icon='turtle_helmet'),
         k('navigation', 'p', stat('boat_one_cm', km(20)), 'Le batelier', 'The Boatman',
           "Vingt kilomètres en bateau.", "Twenty kilometres by boat.", icon='oak_boat')],
        [k('cavalier', 'p', stat('horse_one_cm', km(20)), 'Le cavalier', 'The Rider',
           "Vingt kilomètres à cheval.", "Twenty kilometres on horseback.", icon='saddle'),
         k('rails', 'p', stat('minecart_one_cm', km(10)), 'Le cheminot', 'The Railwayman',
           "Dix kilomètres en wagonnet.", "Ten kilometres by minecart.", icon='minecart'),
         k('lave', 'n', stat('strider_one_cm', km(1)), "Sur la mer de feu", 'On the Sea of Fire',
           "Un kilomètre à dos d'arpenteur, sur la lave du Nether.", "A kilometre on a strider, across Nether lava.", icon='warped_fungus_on_a_stick')],
        [k('planeur', 'n', stat('aviate_one_cm', km(10)), 'Les ailes', 'Wings',
           "Dix kilomètres en vol plané avec des élytres, trouvées dans les cités de l'End.", "Ten kilometres gliding with elytra, found in End cities.", icon='elytra'),
         k('comete', 'f', stat('aviate_one_cm', km(200)), 'La comète', 'The Comet',
           "Deux cents kilomètres dans le ciel. Les Étoiles te reconnaissent.", "Two hundred kilometres in the sky. The Stars know you.", icon='firework_rocket')],
        [k('grimpe', 'p', stat('climb_one_cm', km(1)), "L'échelle sans fin", 'The Endless Ladder',
           "Un kilomètre d'échelles et de lianes.", "A kilometre of ladders and vines.", icon='ladder')],
    ])

# ---------------------------------------------------------------- 2. Quantités
MONTAGNES = tree(
    'montagnes', 3, 'minecraft:diamond_pickaxe', ('Les montagnes', 'Mountains of Things'),
    ("Miner, bâtir, amasser, sans compter. Enfin si, on compte.", 'Mine, build, hoard. Someone is counting.'),
    k('carriere', 'p', brk('stone', 500), 'La carrière', 'The Quarry',
      "Casse cinq cents blocs de pierre. C'est l'échauffement.", "Break five hundred stone blocks. Just a warm-up.",
      icon='stone_pickaxe'),
    [
        [k('tunnelier', 'n', brk('stone', 5000), 'Le tunnelier', 'The Tunneller',
           "Cinq mille blocs de pierre. Une foreuse aide, une pioche enchantée aussi.", "Five thousand stone blocks. A drill helps, so does an enchanted pick.", icon='iron_pickaxe'),
         k('abysses', 'n', brk('deepslate', 10000), 'Le ventre du monde', 'Belly of the World',
           "Dix mille blocs d'ardoise des abîmes.", "Ten thousand blocks of deepslate.", icon='deepslate')],
        [k('diamants', 'n', it('diamond', 128), 'Deux piles bleues', 'Two Blue Stacks',
           "Tiens cent vingt-huit diamants à la fois.", "Hold a hundred and twenty-eight diamonds at once."),
         k('emeraudes', 'n', it('emerald', 512), 'Le trésor marchand', "Merchant's Hoard",
           "Huit piles d'émeraudes. Les villageois te salueront bien bas.", "Eight stacks of emeralds. Villagers will bow."),
         k('debris', 'n', brk('ancient_debris', 48), 'Les débris', 'Ancient Debris',
           "Extrais quarante-huit débris antiques du Nether.", "Mine forty-eight ancient debris in the Nether.", icon='ancient_debris')],
        [k('fer_stock', 'n', it('iron_block', 128), 'La forteresse de fer', 'Iron Reserve',
           "Cent vingt-huit blocs de fer : plus de mille lingots.", "A hundred and twenty-eight iron blocks: over a thousand ingots."),
         k('or_stock', 'n', it('gold_block', 64), 'La salle du trésor', 'The Treasury',
           "Une pile de blocs d'or.", "A stack of gold blocks.")],
        [k('inventaire_terre', 'p', it('dirt', 2304), 'Le sac de terre', 'Nothing but Dirt',
           "Trente-six piles de terre : l'inventaire entier. Personne ne te demande pourquoi.", "Thirty-six stacks of dirt: the whole inventory. Nobody asks why."),
         k('sable', 'p', brk('sand', 3000), 'Le désert recule', 'The Shrinking Desert',
           "Retire trois mille blocs de sable.", "Remove three thousand sand blocks.", icon='sand')],
        [k('torches', 'p', ('place', 'minecraft:torch', 1000), 'Mille lumières', 'A Thousand Lights',
           "Pose mille torches. La nuit ne sait plus où aller.", "Place a thousand torches. Night has nowhere left to go.", icon='torch'),
         k('artificier', 'n', ('place', 'minecraft:tnt', 500), "L'artificier", 'The Demolisher',
           "Cinq cents TNT posées. Éloigne-toi de chez toi.", "Five hundred TNT placed. Do it far from home.", icon='tnt')],
        [k('niveau30', 'p', ('xp', 30), 'Niveau trente', 'Level Thirty',
           "Atteins le niveau 30, de quoi payer les meilleurs enchantements.", "Reach level 30, enough for the best enchantments.", icon='experience_bottle'),
         k('niveau100', 'g', ('xp', 100), 'La centaine', 'One Hundred',
           "Niveau cent. Surtout, ne meurs pas maintenant.", "Level one hundred. Whatever you do, do not die now.", icon='enchanting_table')],
    ])

# ---------------------------------------------------------------- 3. Exploits
EXPLOITS = tree(
    'exploits', 5, 'minecraft:bow', ('Les exploits', 'Feats'),
    ("Des gestes que l'on raconte aux veillées.", 'Deeds told around the fire.'),
    k('gloire', 'p', stat('mob_kills', 100), 'Faire ses preuves', 'Prove Yourself',
      "Cent créatures vaincues. Maintenant, on peut parler d'exploits.", "A hundred creatures slain. Now we may talk of feats.",
      icon='iron_sword'),
    [
        [k('oeil', 'n', adv('adventure/sniper_duel'), 'Le duel lointain', 'Sniper Duel',
           "Tue un squelette d'une flèche à plus de cinquante blocs.", "Kill a skeleton with an arrow from over fifty blocks.", icon='bow'),
         k('mouche', 'n', adv('adventure/bullseye'), 'Dans le mille', 'Bullseye',
           "Touche le centre d'un bloc cible à au moins trente blocs de distance.", "Hit the centre of a target block from thirty blocks away.", icon='target'),
         k('doublon', 'n', adv('adventure/two_birds_one_arrow'), 'Deux d’un trait', 'Two Birds, One Arrow',
           "Abats deux fantômes d'un seul carreau : une arbalète enchantée de perforation.", "Take two phantoms with one bolt: a crossbow with piercing.", icon='crossbow')],
        [k('foudre', 'n', adv('adventure/very_very_frightening'), "Le doigt du ciel", 'Finger of the Sky',
           "Foudroie un villageois au trident canalisateur, pendant un orage. Les Comptoirs n'approuvent pas.", "Strike a villager with a channeling trident in a storm. The Trading Posts disapprove.", icon='trident'),
         k('chute', 'n', adv('adventure/fall_from_world_height'), 'Le grand saut', 'The Big Drop',
           "Tombe du plafond du monde jusqu'au fond, et survis.", "Fall from the top of the world to the bottom, and survive.", icon='feather')],
        [k('totem', 'n', adv('adventure/totem_of_undying'), "Pas aujourd'hui", 'Not Today',
           "Trompe la mort avec un totem d'immortalité.", "Cheat death with a totem of undying.", icon='totem_of_undying'),
         k('village', 'n', adv('adventure/hero_of_the_village'), 'Le héros du village', 'Hero of the Village',
           "Repousse un raid.", "Defeat a raid.", icon='emerald'),
         k('balise', 'g', adv('nether/create_full_beacon'), 'Le phare des Skyzer', 'Skyzer Lighthouse',
           "Une balise sur sa pyramide complète.", "A beacon on its full pyramid.", icon='beacon')],
        [k('renvoi', 'n', adv('nether/return_to_sender'), "Retour à l'envoyeur", 'Return to Sender',
           "Tue un ghast avec sa propre boule de feu.", "Kill a ghast with its own fireball.", icon='fire_charge'),
         k('alliance', 'n', adv('nether/uneasy_alliance'), 'Le rescapé', 'Uneasy Alliance',
           "Sauve un ghast du Nether, amène-le dans le monde... puis tue-le.", "Rescue a ghast from the Nether, bring it home... then kill it.", icon='ghast_tear')],
        [k('wither', 'n', kill('wither', 1), 'Les trois têtes', 'Three Heads',
           "Invoque et abats le Wither.", "Summon and slay the Wither.", icon='nether_star'),
         k('dragon', 'g', kill('ender_dragon', 1), 'Le seigneur de l’End', 'Lord of the End',
           "Terrasse le dragon de l'End.", "Bring down the Ender Dragon.", icon='dragon_head'),
         k('gardien_profond', 'f', kill('warden', 1), 'Le colosse', 'The Blind Colossus',
           "Vaincs un Warden. La plupart des sages se contentent de l'éviter.", "Defeat a Warden. Wiser people simply avoid it.", icon='sculk_shrieker')],
        [k('legion', 'g', stat('mob_kills', 10000), 'La légion', 'The Legion',
           "Dix mille créatures. Une ferme à monstres n'est pas interdite.", "Ten thousand creatures. A mob farm is not forbidden.", icon='netherite_sword'),
         k('mini_boss', 'n', ('event', 'mini_boss_defeated', 10), 'Les dix veilleurs', 'Ten Keepers',
           "Vaincs dix gardiens de Ruine.", "Defeat ten Ruin keepers.", icon='golden_sword'),
         k('gardiens', 'g', ('event', 'guardian_defeated', 2), 'Les Gardiens', 'The Guardians',
           "Fais tomber deux grands Gardiens : la Sève, l'Engrenage ou les Étoiles.", "Bring down two great Guardians: Sap, Gear or Stars.", icon='netherite_ingot')],
    ])

# ---------------------------------------------------------------- 4. Secrets
SECRETS = tree(
    'secrets', 7, 'minecraft:ender_eye', ('Les murmures', 'Whispers'),
    ('Des titres qui n’en disent pas trop.', 'Titles that say little.'),
    k('murmure', 'p', ('check',), 'Écoute bien', 'Listen Closely',
      "Personne ne t'expliquera tout. Lis entre les lignes : chaque énigme cache un geste que les Skyzer trouvaient amusant, ou sacré.",
      "Nobody will explain it all. Read between the lines: every riddle hides a gesture the Skyzer found funny, or sacred.",
      icon='writable_book'),
    [
        [k('cloche', 'p', stat('bell_ring', 100), 'Pour qui sonne-t-il', 'For Whom It Tolls',
           "Le bronze a cent choses à dire, une à la fois.", "The bronze has a hundred things to say, one at a time.", icon='bell'),
         k('musicien', 'p', stat('play_noteblock', 200), 'La petite musique', 'Little Tune',
           "Deux cents notes tirées d'une boîte en bois.", "Two hundred notes drawn from a wooden box.", icon='note_block'),
         k('prairie', 'n', adv('adventure/play_jukebox_in_meadows'), "La mélodie de l'herbe", 'Sound of the Meadow',
           "Offre un disque aux fleurs d'une prairie de montagne.", "Play a record to the flowers of a mountain meadow.", icon='jukebox')],
        [k('gateau', 'p', stat('eat_cake_slice', 50), 'Le mensonge', 'The Lie',
           "Il existait donc. Cinquante parts.", "So it was real. Fifty slices.", icon='cake')],
        [k('dormeur', 'p', stat('sleep_in_bed', 100), 'Le grand dormeur', 'The Great Sleeper',
           "Cent nuits sautées.", "A hundred nights skipped.", icon='red_bed'),
         k('insomnie', 'n', stat('time_since_rest', 240000), 'Les yeux ouverts', 'Wide Awake',
           "Reste dix jours de jeu sans fermer l'œil. Ce qui plane au-dessus de toi l'aura remarqué.", "Ten game days without sleep. What circles above has noticed.", icon='phantom_membrane'),
         k('survivant', 'n', stat('time_since_death', 720000), 'Dix heures sans mourir', 'Untouched',
           "Dix heures de jeu sans une seule mort.", "Ten hours of play without a single death.", icon='golden_apple')],
        [k('pecheur', 'p', stat('fish_caught', 100), 'Le silence du lac', 'Quiet Waters',
           "Cent prises au bout d'un fil.", "A hundred catches on a line.", icon='fishing_rod'),
         k('eleveur', 'p', stat('animals_bred', 200), "L'arche", 'The Ark',
           "Deux cents naissances sous ta garde.", "Two hundred births in your care.", icon='wheat'),
         k('marchand', 'n', stat('traded_with_villager', 500), 'Hmm, hmm', 'Hmm, Hmm',
           "Cinq cents marchés conclus avec des gens au grand nez.", "Five hundred deals with the big-nosed folk.", icon='emerald_block')],
        [k('bouclier', 'p', stat('damage_blocked_by_shield', 10000), 'Le rempart', 'The Rampart',
           "Le bois et le fer encaissent mille points de dégâts à ta place (les statistiques comptent en dixièmes).", "Wood and iron take a thousand damage for you (statistics count in tenths).", icon='shield'),
         k('enchanteur', 'n', stat('enchant_item', 100), 'Les mots illisibles', 'Unreadable Words',
           "Cent objets confiés à la table aux runes.", "A hundred items given to the table of runes.", icon='lapis_lazuli')],
        [k('ruines', 'n', ('event', 'ruin_found', 15), 'Les pierres parlent', 'Stones Speak',
           "Quinze vestiges découverts.", "Fifteen remains discovered.", icon='mossy_cobblestone'),
         k('restaurateur', 'n', ('event', 'ruin_restored', 5), "Ce qui fut debout", 'What Once Stood',
           "Cinq Ruines rendues à leur gloire.", "Five ruins restored to glory.", icon='chiseled_stone_bricks')],
        [k('fidele', 'p', ('event', 'daily_claimed', 14), 'Le rendez-vous', 'The Appointment',
           "Quatorze visites à qui n'attend qu'une fois par jour.", "Fourteen visits to one who waits only once a day.", icon='clock'),
         k('contrats', 'n', ('event', 'contract_done', 50), 'La parole donnée', 'Word Kept',
           "Cinquante contrats honorés.", "Fifty contracts honoured.", icon='paper'),
         k('ancien', 'f', stat('play_time', 7200000), 'Cent heures', 'A Hundred Hours',
           "Cent heures de jeu. Le monde a fini par te considérer comme l'un des siens.", "A hundred hours of play. The world counts you as one of its own.", icon='nether_star')],
    ])

CHAPTERS = [VOYAGES, MONTAGNES, EXPLOITS, SECRETS]
