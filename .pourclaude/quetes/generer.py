"""Génère les quêtes depuis fiches/*.py, simule un joueur, dessine un aperçu.

    python -I generer.py --check    contrôle seul
    python -I generer.py            contrôle puis écrit config/skyzer_beyond/chronicles
    python -I generer.py --apercu   dessine aussi apercu/<chapitre>.png
"""
import glob, hashlib, json, os, re, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pack  # noqa: E402
from titres import TITRES  # noqa: E402
from cosmetiques import AURAS  # noqa: E402

CHRONICLES = os.path.join(pack.ROOT, 'config', 'skyzer_beyond', 'chronicles')
MANIFEST = os.path.join(HERE, 'genere.json')
# importance : (Éclats, XP, forme, taille)
TIERS = {'p': (1.5, 10, 'square', 1.0), 'n': (3, 25, 'circle', 1.2), 'g': (12, 80, 'hexagon', 1.5),
         'f': (60, 300, 'gear', 2.0), 'r': (5, 20, 'diamond', 1.0)}
GROUPS = [{'id': i, 'title': {'fr_fr': fr, 'en_us': en}, 'order': o, 'color': col} for i, fr, en, o, col in (
    ('technologie', 'Technologie', 'Technology', 10, '#fb923c'), ('magie', 'Magie', 'Magic', 20, '#a78bfa'),
    ('exploration', 'Exploration', 'Exploration', 30, '#38bdf8'), ('combat', 'Combat', 'Combat', 40, '#ef4444'),
    ('vie', 'Vie', 'Life', 50, '#84cc16'), ('construction', 'Construction', 'Building', 60, '#d6a562'),
    ('defis', 'Défis', 'Challenges', 70, '#fbbf24'))]
# forme des objectifs des fiches : type -> (champ de la cible, champ du nombre)
GOALS = {'item': ('item', 'count'), 'deliver': ('item', 'count'), 'kill': ('entity', 'count'),
         'place': ('block', 'count'), 'break': ('block', 'count'), 'dimension': ('dimension', None),
         'biome': ('biome', None), 'structure': ('structure', None), 'advancement': ('advancement', None),
         'stat': ('stat', 'value'), 'xp': (None, 'level'), 'energy': (None, 'amount'), 'fluid': ('fluid', 'amount'),
         'event': ('event', 'count'), 'check': (None, None)}
KINDS = {'dimension': 'visit_dimension', 'biome': 'visit_biome', 'structure': 'visit_structure', 'xp': 'xp_level',
         'deliver': 'item', 'check': 'checkbox'}
EVENTS = ('borne_used shop_sold shop_bought contract_done daily_claimed crew_joined domain_created codex_read '
          'ruin_found ruin_restored mini_boss_defeated guardian_defeated messenger_received stall_opened '
          'trade_done city_quarter city_boss').split()


def load_sheets(only=()):
    """only : noms de fiches ; les autres fiches en cours d'écriture peuvent être cassées sans gêner."""
    chapters, sources, mine = [], set(), set()
    for path in sorted(glob.glob(os.path.join(HERE, 'fiches', '*.py'))):
        name = os.path.basename(path)[:-3]
        try:
            ns = runpy.run_path(path)
            ns['CHAPTERS']
        except (Exception, SystemExit):
            if only and name not in only:
                continue
            raise
        chapters += ns['CHAPTERS']
        sources |= set(ns.get('SOURCES', ()))
        if name in only:
            mine |= {c['id'] for c in ns['CHAPTERS']}
    return chapters, sources, mine


def check_layout(c):
    """Lecture de gauche à droite, aucun trait qui traverse une quête."""
    errors, spot = [], {q['id']: q for q in c['quests']}
    for q in c['quests']:
        for d in q['after']:
            p = spot.get(d)
            if not p:
                continue
            if p['x'] >= q['x']:
                errors.append(f"{q['id']} : placée à gauche de son prérequis {d}")
            vx, vy = q['x'] - p['x'], q['y'] - p['y']
            for o in c['quests']:
                if o is p or o is q or not (vx or vy):
                    continue
                k = max(0, min(1, ((o['x'] - p['x']) * vx + (o['y'] - p['y']) * vy) / (vx * vx + vy * vy)))
                gap = ((p['x'] + k * vx - o['x']) ** 2 + (p['y'] + k * vy - o['y']) ** 2) ** 0.5
                if gap < TIERS[o['tier']][3] * 0.4:
                    errors.append(f"{c['id']} : le trait {d} -> {q['id']} traverse {o['id']}")
    return errors


def check(chapters, sources):
    known = pack.items()
    recipes, tags = pack.load()
    need = pack.needs(recipes, tags, sources)
    errors, quests = [], {}
    for c in chapters:
        for q in c['quests']:
            if q['id'] in quests:
                errors.append(f"{q['id']} : identifiant en double")
            quests[q['id']] = q

    ancestors = {}

    def up(i, seen=()):
        if i in seen:
            errors.append(f'{i} : cycle de dépendances')
            return set()
        if i not in ancestors:
            out = set()
            for d in quests[i]['after']:
                if d in quests:
                    out |= {d} | up(d, seen + (i,))
            ancestors[i] = out
        return ancestors[i]

    # Almost Unified : les recettes ne donnent plus l'objet écarté, on demande son remplaçant.
    swapped = pack.unified(tags)
    for q in quests.values():
        q['icon'] = swapped.get(q['icon'], q['icon'])
        q['goals'] = [(o[0], swapped.get(o[1], o[1]), *o[2:]) if o[0] in ('item', 'deliver') else o for o in q['goals']]
    asked = {o[1] for q in quests.values() for o in q['goals'] if o[0] in ('item', 'deliver')}
    structures, advancements = pack.data_ids()
    registries = {'entity': pack.registry('entities'), 'block': pack.registry('block'),
                  'biome': pack.registry('biome'), 'dimension': pack.registry('dimension'),
                  'fluid': pack.registry('fluid'), 'structure': structures, 'advancement': advancements,
                  'event': EVENTS, 'item': known}
    if len(chapters) > 20:
        errors += [f'{i} : titre posé sur une quête absente' for i in TITRES if i not in quests]
        errors += [f'{i} : aura posée sur une quête absente' for i in AURAS if i not in quests]
    for c in chapters:
        errors += check_layout(c)
        spots = []
        for q in c['quests']:
            i = q['id']
            if not re.fullmatch(r'[a-z0-9_]{1,48}', i):
                errors.append(f'{i} : identifiant invalide')
            for d in q['after']:
                if d not in quests:
                    errors.append(f'{i} : dépendance inconnue {d}')
            for lang, limit, field in (('fr', 96, 'title'), ('en', 96, 'title'), ('fr', 2000, 'text'), ('en', 2000, 'text')):
                value = q[field][lang == 'en']
                if not value or len(value) > limit:
                    errors.append(f'{i} : {field} {lang} vide ou trop long')
            for other in spots:
                size = (TIERS[q['tier']][3] + TIERS[other['tier']][3]) / 2
                if abs(q['x'] - other['x']) < size and abs(q['y'] - other['y']) < size:
                    errors.append(f"{i} : chevauche {other['id']}")
            spots.append(q)
            if not re.fullmatch(r'[a-z0-9_.:/-]+', q['icon']) or q['icon'] not in known:
                errors.append(f"{i} : icône inconnue {q['icon']}")
            before = {o[1] for a in up(i) for o in quests[a]['goals'] if o[0] in ('item', 'deliver')}
            for goal in q['goals']:
                kind = goal[0]
                if kind not in GOALS:
                    errors.append(f'{i} : objectif inconnu {kind}')
                    continue
                field, number = GOALS[kind]
                if number and (len(goal) < 2 or not isinstance(goal[-1], int) or goal[-1] < 1):
                    errors.append(f'{i} : nombre manquant ({kind})')
                if field in registries and goal[1] not in registries[field]:
                    errors.append(f'{i} : {field} inconnu {goal[1]}')
                    continue
                if kind not in ('item', 'deliver'):
                    continue
                item = goal[1]
                if item not in need:
                    errors.append(f'{i} : objet inobtenable {item}')
                else:
                    for machine in need[item]:
                        if machine in asked and machine != item and machine not in before:
                            errors.append(f'{i} : {item} exige {machine}, absent des prérequis')
    eclats = sum(TIERS[q['tier']][0] for q in quests.values())
    print(f'{len(chapters)} chapitres, {len(quests)} quêtes, {eclats:.0f} Éclats')
    return errors


def goal_json(goal):
    kind = goal[0]
    field, number = GOALS[kind]
    out = {'type': KINDS.get(kind, kind)}
    if field:
        out[field] = goal[1]
    if number:
        out[number] = goal[-1]
    if kind == 'deliver':
        out['consume'] = True
    return out


def text(pair):
    return {'fr_fr': pair[0], 'en_us': pair[1]}


def documents(chapters):
    docs = {}
    for c in chapters:
        base = f"chapters/{c['id']}"
        docs[f'{base}/chapter.json'] = {
            'id': c['id'], 'title': text(c['title']), 'description': text(c['text']), 'icon': {'item': c['icon']},
            'group': c['group'], 'act': int(c['group'][5:]) if c['group'].startswith('acte_') else 0, 'order': c['order']}
        for q in c['quests']:
            cents, xp, shape, size = TIERS[q['tier']]
            d = {'id': q['id'], 'title': text(q['title']), 'description': text(q['text']),
                 'icon': {'item': q['icon']}, 'x': q['x'], 'y': q['y'], 'shape': shape, 'size': size,
                 'objectives': [goal_json(g) for g in q['goals']],
                 'rewards': [{'type': 'eclats', 'cents': round(cents * 100)}, {'type': 'xp', 'points': xp}]
                 + [{'type': 'item', 'item': i, 'count': n} for i, n in q['gifts']]
                 + ([{'type': 'title', 'id': TITRES[q['id']][0]}] if q['id'] in TITRES else [])
                 + ([{'type': 'cosmetic', 'id': AURAS[q['id']][0]}] if q['id'] in AURAS else [])}
            if q['tier'] == 'r':
                d['repeatable'], d['repeat_cooldown_seconds'], d['optional'] = True, 86400, True
            if q['sets_act']:
                d['sets_act'] = q['sets_act']
            if q['after']:
                d['dependencies'] = {'mode': 'any' if q['any'] else 'all', 'quests': q['after']}
            docs[f"{base}/quests/{q['id']}.json"] = d
    return docs


def digest(path):
    with open(path, 'rb') as f:
        return hashlib.sha1(f.read().replace(b'\r\n', b'\n')).hexdigest()


def write(chapters):
    old = json.load(open(MANIFEST, encoding='utf-8')) if os.path.exists(MANIFEST) else {}
    edited = [p for p, h in old.items()
              if os.path.exists(os.path.join(CHRONICLES, p)) and digest(os.path.join(CHRONICLES, p)) != h]
    if edited:
        raise SystemExit('Retouchés hors des fiches (éditeur en jeu ?), rien écrit :\n  ' + '\n  '.join(edited))
    new = {}
    for rel, doc in documents(chapters).items():
        path = os.path.join(CHRONICLES, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
        new[rel] = digest(path)
    for rel in set(old) - set(new):
        path = os.path.join(CHRONICLES, rel)
        if os.path.exists(path):
            os.remove(path)
    groups_path = os.path.join(CHRONICLES, 'groups.json')
    groups = json.load(open(groups_path, encoding='utf-8-sig'))
    ids = {g['id'] for g in GROUPS}
    groups = [g for g in groups if g['id'] not in ids] + GROUPS
    with open(groups_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(groups, ensure_ascii=False, indent=2) + '\n')
    titles_path = os.path.join(CHRONICLES, '..', 'titles', 'titles.json')
    titles = json.load(open(titles_path, encoding='utf-8-sig'))
    mine = {v[0]: {'id': v[0], 'text': text(v[1:3]), 'color': v[3]} for v in TITRES.values()}
    titles['titles'] = [x for x in titles['titles'] if x['id'] not in mine] + list(mine.values())
    with open(titles_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(titles, ensure_ascii=False, indent=2) + '\n')
    auras_path = os.path.join(CHRONICLES, '..', 'cosmetics', 'cosmetics.json')
    auras = json.load(open(auras_path, encoding='utf-8-sig'))
    new = {v[0]: {'id': v[0], 'type': 'particle', 'particle': v[3], 'count': v[4], 'name': text(v[1:3])}
           for v in AURAS.values()}
    auras['cosmetics'] = [x for x in auras['cosmetics'] if x['id'] not in new] + list(new.values())
    with open(auras_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(auras, ensure_ascii=False, indent=2) + '\n')
    with open(MANIFEST, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(new, f, indent=1, sort_keys=True)
    print(f'{len(new)} fichiers écrits')


if __name__ == '__main__':
    only = tuple(a.split('=', 1)[1] for a in sys.argv if a.startswith('--only='))
    chapters, sources, mine = load_sheets(only)
    problems = check(chapters, sources)
    if only:
        chapters = [c for c in chapters if c['id'] in mine]
        ids = mine | {q['id'] for c in chapters for q in c['quests']}
        problems = [p for p in problems if p.split(' : ')[0] in ids]
        print(f"vous : {len(chapters)} chapitres, {sum(len(c['quests']) for c in chapters)} quêtes")
    for p in problems:
        print('ERREUR', p)
    if '--apercu' in sys.argv and not problems:
        import apercu
        seen = apercu.run(chapters, TIERS, shots='--sans-images' not in sys.argv)
        for p in seen:
            print('VU', p)
        problems += seen
    if problems:
        sys.exit(1)
    if '--check' not in sys.argv and not only:
        write(chapters)
