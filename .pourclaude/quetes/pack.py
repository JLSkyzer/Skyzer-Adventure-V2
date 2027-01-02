"""Ce que le pack contient : objets (dump), recettes et tags (jars), machines nécessaires à chaque objet."""
import glob, io, json, os, re, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INSTALL = os.path.join(ROOT, '..', '..', 'Install')

# Machine exigée par un type de recette (objets Create ; les autres types n'en exigent pas).
STATIONS = {
    'create:pressing': ['create:mechanical_press'],
    'create:mixing': ['create:mechanical_mixer', 'create:basin'],
    'create:compacting': ['create:mechanical_press', 'create:basin'],
    'create:milling': ['create:millstone'],
    'create:crushing': ['create:crushing_wheel'],
    'create:cutting': ['create:mechanical_saw'],
    'create:deploying': ['create:deployer'],
    'create:item_application': [],
    'create:filling': ['create:spout'],
    'create:emptying': ['create:item_drain'],
    'create:splashing': ['create:encased_fan'],
    'create:haunting': ['create:encased_fan'],
    'create:mechanical_crafting': ['create:mechanical_crafter'],
    'create:sandpaper_polishing': ['create:sand_paper'],
}


def jars():
    out = sorted(glob.glob(os.path.join(ROOT, 'mods', '*.jar')))
    base = [os.path.join(INSTALL, 'versions', '1.20.1', '1.20.1.jar')]
    # les tags forge:* (lingots, pépites, plaques...) viennent de Forge, pas des mods
    base += glob.glob(os.path.join(INSTALL, 'libraries', 'net', 'minecraftforge', 'forge', '1.20.1-47.4.20',
                                   '*universal.jar'))
    return base + out


def items():
    known = {}
    for path in glob.glob(os.path.join(ROOT, '.pourclaude', 'dumpcontent', '*', 'item.json')):
        with open(path, encoding='utf-8') as f:
            known.update(json.load(f))
    return known


def registry(name):
    """Identifiants du dump : entities, block, biome, dimension, fluid."""
    known = {}
    for path in glob.glob(os.path.join(ROOT, '.pourclaude', 'dumpcontent', '*', name + '.json')):
        with open(path, encoding='utf-8') as f:
            known.update(json.load(f))
    return known


def data_ids():
    """(structures, progrès) déclarés par les jars."""
    out = {'worldgen/structure': set(), 'advancements': set()}
    for jar in jars():
        with zipfile.ZipFile(jar) as z:
            for n in z.namelist():
                m = re.match(r'data/([^/]+)/(worldgen/structure|advancements)/(.+)\.json$', n)
                if m:
                    out[m[2]].add(f'{m[1]}:{m[3]}')
    return out['worldgen/structure'], out['advancements']


def unified(tags):
    """objet écarté par Almost Unified -> l'objet que les recettes donnent à sa place."""
    with open(os.path.join(ROOT, 'config', 'almostunified', 'unify.json'), encoding='utf-8') as f:
        cfg = json.load(f)
    known, out = items(), {}
    for pattern in cfg['tags']:
        for material in cfg['materials']:
            members = [i for i in dict.fromkeys(expand(pattern.replace('{material}', material), tags)) if i in known]
            for mod in cfg['modPriorities']:
                best = [i for i in members if i.startswith(mod + ':')]
                if best:
                    out.update({i: best[0] for i in members if not i.startswith(mod + ':')})
                    break
    return out


def _read(z, name):
    return json.loads(z.read(name).decode('utf-8-sig'), strict=False)


def load():
    """(recettes, tags d'objets) de tous les jars, jars imbriqués compris."""
    recipes, tags = {}, {}
    namespaces = {k.split(':')[0] for k in items()}

    def scan(z):
        for n in z.namelist():
            if n.startswith('META-INF/jarjar/') and n.endswith('.jar'):
                scan(zipfile.ZipFile(io.BytesIO(z.read(n))))
                continue
            m = re.match(r'data/([^/]+)/(recipes|tags/items)/(.+)\.json$', n)
            if not m:
                continue
            try:
                data = _read(z, n)
            except (ValueError, UnicodeDecodeError):
                continue
            key = f'{m[1]}:{m[3]}'
            if m[2] == 'recipes':
                if all(_met(c, namespaces) for c in data.get('conditions', [])):
                    recipes[key] = data
            else:
                if data.get('replace'):
                    tags[key] = []
                tags.setdefault(key, []).extend(v if isinstance(v, str) else v['id'] for v in data.get('values', []))

    for jar in jars():
        with zipfile.ZipFile(jar) as z:
            scan(z)
    return recipes, tags


def _met(c, namespaces):
    t = c.get('type', '')
    if t == 'forge:mod_loaded':
        return c['modid'] in namespaces
    if t == 'forge:not':
        return not _met(c['value'], namespaces)
    if t == 'forge:and':
        return all(_met(v, namespaces) for v in c['values'])
    if t == 'forge:or':
        return any(_met(v, namespaces) for v in c['values'])
    if t == 'forge:false':
        return False
    return True


def expand(tag, tags, seen=()):
    for v in tags.get(tag, []):
        if v.startswith('#'):
            if v[1:] not in seen:
                yield from expand(v[1:], tags, seen + (tag,))
        else:
            yield v


def _stacks(node):
    """Sorties d'un nœud de résultat."""
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for x in node:
            yield from _stacks(x)
    elif isinstance(node, dict):
        v = node.get('item') or node.get('result')
        if v:
            yield from _stacks(v)


def _slots(recipe):
    """Liste des cases d'entrée ; chaque case est la liste de ses choix ({'item'|'tag'}). Les fluides sont ignorés."""
    raw = []
    if isinstance(recipe.get('key'), dict):
        raw = list(recipe['key'].values())
    elif isinstance(recipe.get('ingredients'), list):
        raw = list(recipe['ingredients'])
    elif 'ingredient' in recipe:
        raw = [recipe['ingredient']]
    else:
        raw = [recipe[k] for k in ('base', 'addition', 'template') if k in recipe]
    for slot in raw:
        choices = slot if isinstance(slot, list) else [slot]
        choices = [c for c in choices if isinstance(c, dict) and ('item' in c or 'tag' in c)]
        if choices:
            yield choices


_OUTPUTS = ('results', 'result', 'output', 'outputs', 'itemOutput', 'mainOutput', 'item_output')


def _anywhere(node):
    """Tout ingrédient enfoui dans une recette d'un format propre à un mod."""
    if isinstance(node, list):
        for x in node:
            yield from _anywhere(x)
    elif isinstance(node, dict):
        if isinstance(node.get('item'), str) or isinstance(node.get('tag'), str):
            yield node
        else:
            for x in node.values():
                yield from _anywhere(x)


def normalize(recipes):
    """[(id, type, sorties, cases, machines)]"""
    for rid, r in recipes.items():
        kind = r.get('type', '')
        if kind == 'forge:conditional':
            continue
        if ':' not in kind:
            kind = 'minecraft:' + kind
        stations = list(STATIONS.get(kind, []))
        heat = r.get('heatRequirement') or r.get('heat_requirement')
        if heat in ('heated', 'superheated'):
            stations.append('create:blaze_burner')
        slots = list(_slots(r))
        outputs = list(_stacks(next((r[k] for k in _OUTPUTS if r.get(k)), [])))
        if not slots and not kind.startswith(('minecraft:', 'create:')):
            slots = [[n] for k, v in r.items() if k not in _OUTPUTS for n in _anywhere(v)]
        if kind == 'create:sequenced_assembly':
            slots = list(_slots({'ingredient': r['ingredient']}))
            for step in r['sequence']:
                stations += STATIONS.get(step['type'], [])
                slots += list(_slots(step))[1:]  # la première entrée est la pièce en cours
        if outputs:
            yield rid, kind, outputs, slots, stations


def needs(recipes, tags, sources):
    """objet -> (machines nécessaires au chemin le plus simple). Absent : inaccessible."""
    norm = list(normalize(recipes))
    produced = {o for _, _, outs, _, _ in norm for o in outs}
    best = {}
    for item in items():
        if item.startswith('minecraft:') and item not in produced:
            best[item] = frozenset()
    for item in sources:
        best[item] = frozenset()
    # Ce que la nature fournit même quand une recette existe aussi.
    for item in ('minecraft:iron_ingot', 'minecraft:copper_ingot', 'minecraft:gold_ingot', 'create:raw_zinc'):
        best.setdefault(item, frozenset())
    changed = True
    while changed:
        changed = False
        for _, _, outputs, slots, stations in norm:
            total = set(stations)
            ok = True
            for choices in slots:
                options = []
                for c in choices:
                    for i in ([c['item']] if 'item' in c else expand(c['tag'], tags)):
                        if i in best:
                            options.append(best[i])
                if not options:
                    ok = False
                    break
                total |= min(options, key=lambda s: (len(s), sorted(s)))
            for s in stations:
                if s not in best:
                    ok = False
                    break
                total |= best[s]
            if not ok:
                continue
            value = frozenset(total)
            for o in outputs:
                if o not in best or len(value) < len(best[o]):
                    best[o] = value
                    changed = True
    return best
