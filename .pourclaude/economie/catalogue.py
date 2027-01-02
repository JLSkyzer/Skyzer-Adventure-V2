"""Source du Comptoir. `python -I catalogue.py --check` contrôle, sans option écrit les fichiers."""
import glob, json, os, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHOP = os.path.join(ROOT, 'config', 'skyzer_beyond', 'shop')
BANDS = {0: (0.5, 10), 1: (5, 30), 2: (20, 120), 3: (80, 400), 4: (300, 1000)}
ORDERS = {'materiaux': 'engrenage', 'tech': 'engrenage', 'magie': 'seve', 'agriculture': 'seve',
          'espace': 'etoiles', 'exploration': 'etoiles'}
CATEGORIES = [('materiaux', 'minecraft:iron_ingot', 'Matériaux', 'Materials'),
              ('agriculture', 'minecraft:wheat', 'Agriculture', 'Farming'),
              ('exploration', 'minecraft:compass', 'Exploration', 'Exploration'),
              ('magie', 'botania:mana_pearl', 'Magie', 'Magic'),
              ('tech', 'create:brass_ingot', 'Tech', 'Tech'),
              ('espace', 'ad_astra:desh_ingot', 'Espace', 'Space')]

# Étapes de quête : jamais en vente (validées par possession).
JALONS = set('''create:andesite_alloy create:brass_ingot create:brass_casing create:electron_tube
create:precision_mechanism create:sturdy_sheet create:crushing_wheel create:rotation_speed_controller
botania:manasteel_ingot botania:mana_pearl botania:mana_diamond botania:elementium_ingot botania:dragonstone
botania:terrasteel_ingot botania:life_essence ad_astra:desh_ingot ad_astra:desh_plate ad_astra:steel_ingot
ad_astra:ostrum_ingot ad_astra:calorite_ingot ad_astra:etrionic_core mekanism:basic_control_circuit
mekanism:steel_casing immersiveengineering:ingot_steel'''.split())

# Une ligne : objet palier prix [limite_achat_jour] [=rachat/limite_vente] [#id_existant]
# Prix en Éclats.
TABLE = {
    'materiaux': '''
minecraft:iron_ingot 0 2.5 64 =0.2/32 #fer
minecraft:copper_ingot 0 2 =0.15/40 #cuivre
minecraft:gold_ingot 0 4 64 =0.4/16
minecraft:coal 0 1 =0.1/64
minecraft:redstone 0 1
minecraft:lapis_lazuli 0 1.5
minecraft:quartz 0 1.5
minecraft:glowstone_dust 0 1.5
minecraft:stone 0 0.5
minecraft:cobblestone 0 0.5
minecraft:deepslate 0 0.5
minecraft:sand 0 0.5
minecraft:gravel 0 0.5
minecraft:dirt 0 0.5
minecraft:glass 0 0.8
minecraft:brick 0 0.8
minecraft:clay_ball 0 0.8
minecraft:terracotta 0 1
minecraft:oak_log 0 1 =0.1/64
minecraft:spruce_log 0 1
minecraft:birch_log 0 1
minecraft:jungle_log 0 1.5
minecraft:dark_oak_log 0 1.5
minecraft:cherry_log 0 2
minecraft:bamboo 0 0.5
minecraft:white_wool 0 2 =0.2/32
minecraft:flint 0 0.8
minecraft:obsidian 1 6 64
minecraft:prismarine_shard 1 5 64
minecraft:prismarine_crystals 1 6 64
minecraft:nether_brick 1 5 64
minecraft:end_stone 1 8 64
minecraft:amethyst_shard 1 7 64
minecraft:slime_ball 1 9 32
create:zinc_ingot 1 5 64
mekanism:ingot_tin 1 5 64
mekanism:ingot_osmium 1 7 64
immersiveengineering:ingot_aluminum 1 7 64
immersiveengineering:ingot_lead 1 7 64
immersiveengineering:ingot_silver 1 7 64
immersiveengineering:ingot_nickel 1 7 64
create:limestone 0 0.5
create:scoria 0 0.6
''',
    'agriculture': '''
minecraft:wheat 0 0.8 =0.1/64
minecraft:carrot 0 0.8 =0.1/64
minecraft:potato 0 0.8 =0.1/64
minecraft:beetroot 0 0.8
minecraft:sugar_cane 0 0.8 =0.1/64
minecraft:pumpkin 0 1.5 =0.2/32
minecraft:melon_slice 0 0.5
minecraft:apple 0 1
minecraft:sweet_berries 0 0.8
minecraft:cocoa_beans 0 1.5
minecraft:wheat_seeds 0 0.5
minecraft:pumpkin_seeds 0 1
minecraft:melon_seeds 0 1
minecraft:beetroot_seeds 0 0.8
minecraft:oak_sapling 0 1
minecraft:spruce_sapling 0 1
minecraft:birch_sapling 0 1
minecraft:cherry_sapling 0 3
minecraft:egg 0 0.8
minecraft:honey_bottle 0 4
minecraft:bone_meal 0 0.5
minecraft:leather 0 3 =0.4/16
minecraft:feather 0 1
minecraft:string 0 1.5 =0.2/32
minecraft:bone 0 1.5 =0.2/32
minecraft:gunpowder 0 3 =0.4/16
minecraft:ink_sac 0 1
minecraft:honeycomb 0 2
minecraft:cooked_beef 0 3
minecraft:bread 0 2
minecraft:golden_carrot 1 6 64
minecraft:nether_wart 1 8 32
''',
    'exploration': '''
minecraft:torch 0 0.5
minecraft:lantern 0 3
minecraft:ladder 0 0.5
minecraft:scaffolding 0 0.6
minecraft:arrow 0 0.5
minecraft:compass 0 8
minecraft:map 0 5
minecraft:clock 1 12 8
minecraft:name_tag 1 25 8
minecraft:saddle 2 40 2
minecraft:lead 1 8 8
minecraft:experience_bottle 2 20 32
minecraft:spyglass 1 10 4
minecraft:firework_rocket 0 2 32 #fusee_artifice
minecraft:ender_pearl 1 12 16 #perle_ender
minecraft:blaze_rod 1 20 16
minecraft:ghast_tear 2 30 8
minecraft:magma_cream 1 10 16
minecraft:phantom_membrane 1 15 16 #membrane_phantom
minecraft:glow_berries 0 1
minecraft:cobweb 1 6 32
minecraft:totem_of_undying 4 600 1
minecraft:heart_of_the_sea 3 200 1
minecraft:nautilus_shell 2 40 4
minecraft:turtle_egg 2 30 4
minecraft:axolotl_bucket 2 40 2
minecraft:music_disc_cat 2 60 1
minecraft:painting 0 2
minecraft:item_frame 0 1.5
minecraft:armor_stand 0 3
minecraft:white_dye 0 0.5
minecraft:black_dye 0 0.5
minecraft:red_dye 0 0.5
minecraft:blue_dye 0 0.5
minecraft:yellow_dye 0 0.5
minecraft:green_dye 0 0.8
waystones:warp_stone 2 60 2
naturescompass:naturescompass 2 50 1
supplementaries:rope 0 1
supplementaries:jar 0 3
''',
    'magie': '''
skyzer_beyond:sap_treat 1 12 32 #friandise_de_seve
botania:fertilizer 1 5 32 #engrais_floral
botania:livingrock 0 1.5
botania:livingwood_log 0 2
botania:mana_powder 1 6 64
botania:white_mystical_flower 0 2
botania:red_mystical_flower 0 2
botania:blue_mystical_flower 0 2
botania:yellow_mystical_flower 0 2
botania:black_mystical_flower 0 2
botania:white_petal 0 0.8
botania:red_petal 0 0.8
botania:blue_petal 0 0.8
botania:yellow_petal 0 0.8
botania:black_petal 0 0.8
botania:pixie_dust 2 25 32
botania:rune_mana 2 40 8
botania:quartz_mana 1 6 64
botania:mana_glass 1 5 64
botania:magnet_ring 3 150 2 #anneau_magnetique
botania:overgrowth_seed 3 250 4 #graine_abondance
botania:black_lotus 3 120 4 #lotus_noir
botania:blacker_lotus 4 450 2 #lotus_tenebreux
minecraft:golden_apple 3 80 4 #pomme_doree
minecraft:glass_bottle 0 0.5
minecraft:book 0 3
minecraft:brewing_stand 1 25 4
''',
    'tech': '''
create:super_glue 1 15 32 #super_colle
create:blaze_cake 2 30 16 #gateau_de_blaze
create:extendo_grip 3 150 4 #poigne_extensible
create:wand_of_symmetry 4 800 2 #baguette_symetrie
skyzer_beyond:brass_chitin 2 50 4 #chitine_laiton
minecraft:netherite_scrap 4 350 2 #debris_netherite
create:shaft 0 0.8
create:cogwheel 0 1
create:large_cogwheel 0 1.5
create:belt_connector 1 5 64
create:andesite_casing 1 6 64
create:wrench 1 10 2
create:goggles 1 10 2
create:dough 0 1
minecraft:rail 0 1
minecraft:powered_rail 1 6 64
minecraft:hopper 1 12 16
minecraft:piston 0 5
minecraft:observer 1 6 32
minecraft:repeater 0 2
minecraft:comparator 0 4
minecraft:dispenser 0 5
minecraft:tnt 1 8 32
minecraft:bucket 0 8
''',
    'espace': '''
ad_astra:ice_shard 1 15 32 #eclat_de_glace
minecraft:shulker_shell 3 120 4 #carapace_shulker
minecraft:echo_shard 3 90 4 #eclat_echo
ad_astra:moon_globe 3 250 2 #globe_lune
ad_astra:cheese 1 5 64
ad_astra:moon_sand 1 5 64
ad_astra:moon_stone 1 5 64
ad_astra:mars_stone 2 20 64
ad_astra:venus_stone 2 20 64
ad_astra:mercury_stone 2 20 64
ad_astra:glacio_stone 2 20 64
ad_astra:iron_plating 1 6 64
ad_astra:steel_plating 2 20 64
ad_astra:desh_plating 3 80 32
ad_astra:launch_pad 2 60 4
ad_astra:space_painting 1 20 2
''',
}


def parse():
    for category, block in TABLE.items():
        for line in block.split('\n'):
            parts = line.split()
            if not parts:
                continue
            a = {'item': parts[0], 'category': category, 'tier': int(parts[1]), 'buy': float(parts[2]),
                 'limit': None, 'sell': None, 'sell_limit': None,
                 'id': parts[0].replace(':', '.').replace('/', '.')}
            for p in parts[3:]:
                if p.startswith('='):
                    price, lim = p[1:].split('/')
                    a['sell'], a['sell_limit'] = float(price), int(lim)
                elif p.startswith('#'):
                    a['id'] = p[1:]
                else:
                    a['limit'] = int(p)
            yield a


def check(articles):
    known = set()
    for path in glob.glob(os.path.join(ROOT, '.pourclaude', 'dumpcontent', '*', 'item.json')):
        with open(path, encoding='utf-8') as f:
            known.update(json.load(f))
    errors, ids, items = [], set(), set()
    for a in articles:
        n = a['item']
        if n not in known:
            errors.append(f'{n} : objet inconnu du dump')
        if a['id'] in ids or n in items:
            errors.append(f'{n} : en double')
        ids.add(a['id'])
        items.add(n)
        if n in JALONS:
            errors.append(f'{n} : étape de quête en vente')
        low, high = BANDS[a['tier']]
        if not low <= a['buy'] <= high:
            errors.append(f'{n} : prix {a["buy"]} hors du palier {a["tier"]}')
        if a['tier'] >= 1 and not a['limit']:
            errors.append(f'{n} : limite journalière manquante')
        if a['sell'] is not None and a['sell'] > 0.4 * a['buy'] + 1e-9:
            errors.append(f'{n} : rachat au-dessus de 40 %')
    sold = [a for a in articles if a['sell'] is not None]
    total = sum(a['sell'] * a['sell_limit'] for a in sold)
    if len(sold) > 15:
        errors.append(f'{len(sold)} articles rachetés (15 au plus)')
    if total > 100:
        errors.append(f'vente maximale {total:.1f} Éclats/jour (100 au plus)')
    print(f'{len(articles)} articles, {len(sold)} rachetés, vente maximale {total:.1f} Éclats/jour')
    return errors


def names(articles):
    """Noms FR/EN lus dans les jars des mods et les langues vanilla."""
    wanted = {a['item'].split(':')[0] for a in articles}
    lang = {'fr_fr': {}, 'en_us': {}}
    for jar in glob.glob(os.path.join(ROOT, 'mods', '*.jar')):
        with zipfile.ZipFile(jar) as z:
            present = set(z.namelist())
            for ns in wanted:
                for code in lang:
                    p = f'assets/{ns}/lang/{code}.json'
                    if p in present:
                        lang[code].update(json.loads(z.read(p).decode('utf-8-sig'), strict=False))
    install = os.path.join(ROOT, '..', '..', 'Install')
    for index in glob.glob(os.path.join(install, 'assets', 'indexes', '5.json')):
        with open(index, encoding='utf-8') as f:
            h = json.load(f)['objects']['minecraft/lang/fr_fr.json']['hash']
        with open(os.path.join(install, 'assets', 'objects', h[:2], h), encoding='utf-8') as f:
            lang['fr_fr'].update(json.load(f))
    display = {}
    for path in glob.glob(os.path.join(ROOT, '.pourclaude', 'dumpcontent', '*', 'item.json')):
        with open(path, encoding='utf-8') as f:
            display.update({k: v['display_name'] for k, v in json.load(f).items()})

    def name(item):
        key = item.replace(':', '.').replace('/', '.')
        en = lang['en_us'].get('item.' + key) or lang['en_us'].get('block.' + key) or display[item]
        fr = lang['fr_fr'].get('item.' + key) or lang['fr_fr'].get('block.' + key) or en
        return {'fr_fr': fr, 'en_us': en}

    return name


def write(articles):
    name = names(articles)
    folder = os.path.join(SHOP, 'articles')
    for category, _, _, _ in CATEGORIES:
        out = []
        for order, a in enumerate((x for x in articles if x['category'] == category), 1):
            e = {'id': a['id'], 'item': a['item'], 'match': 'id', 'category': category, 'order': order,
                 'buyPrice': round(a['buy'] * 100)}
            if a['sell'] is not None:
                e['sellPrice'] = round(a['sell'] * 100)
                e['market'] = {'dailySellLimit': a['sell_limit']}
            if a['limit']:
                e['dailyLimit'] = a['limit']
            if a['tier']:
                e['reputation'] = {'order': ORDERS[category], 'tier': a['tier']}
            e['name'] = name(a['item'])
            out.append(json.dumps(e, ensure_ascii=False))
        with open(os.path.join(folder, category + '.json'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('[\n  ' + ',\n  '.join(out) + '\n]\n')
    cats = [{'id': i, 'order': n, 'icon': icon, 'name': {'fr_fr': fr, 'en_us': en}}
            for n, (i, icon, fr, en) in enumerate(CATEGORIES, 1)]
    with open(os.path.join(SHOP, 'categories.json'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('[\n  ' + ',\n  '.join(json.dumps(c, ensure_ascii=False) for c in cats) + '\n]\n')


if __name__ == '__main__':
    arts = list(parse())
    problems = check(arts)
    for p in problems:
        print('ERREUR', p)
    if problems:
        sys.exit(1)
    if '--check' not in sys.argv:
        write(arts)
        print('écrit')
