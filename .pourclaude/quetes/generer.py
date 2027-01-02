"""Génère les quêtes depuis fiches/*.py, simule un joueur, dessine un aperçu.

    python -I generer.py --check    contrôle seul
    python -I generer.py            contrôle puis écrit config/skyzer_beyond/chronicles
    python -I generer.py --apercu   dessine aussi apercu/<chapitre>.png
"""
import glob, hashlib, json, os, re, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pack  # noqa: E402

CHRONICLES = os.path.join(pack.ROOT, 'config', 'skyzer_beyond', 'chronicles')
MANIFEST = os.path.join(HERE, 'genere.json')
# importance : (Éclats, XP, forme, taille)
TIERS = {'p': (2, 10, 'square', 1.0), 'n': (5, 25, 'circle', 1.2), 'g': (20, 80, 'hexagon', 1.5),
         'f': (100, 300, 'gear', 2.0)}
GROUPS = [{'id': 'technologie', 'title': {'fr_fr': 'Technologie', 'en_us': 'Technology'}, 'order': 10,
           'color': '#fb923c'}]


def load_sheets():
    chapters, sources = [], set()
    for path in sorted(glob.glob(os.path.join(HERE, 'fiches', '*.py'))):
        ns = runpy.run_path(path)
        chapters += ns['CHAPTERS']
        sources |= set(ns.get('SOURCES', ()))
    return chapters, sources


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

    asked = {o[1] for q in quests.values() for o in q['goals'] if o[0] == 'item'}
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
            before = {o[1] for a in up(i) for o in quests[a]['goals'] if o[0] == 'item'}
            for goal in q['goals']:
                if goal[0] != 'item':
                    continue
                item = goal[1]
                if item not in known:
                    errors.append(f'{i} : objet inconnu {item}')
                elif item not in need:
                    errors.append(f'{i} : objet inobtenable {item}')
                else:
                    for machine in need[item]:
                        if machine in asked and machine != item and machine not in before:
                            errors.append(f'{i} : {item} exige {machine}, absent des prérequis')
    eclats = sum(TIERS[q['tier']][0] for q in quests.values())
    print(f'{len(chapters)} chapitres, {len(quests)} quêtes, {eclats} Éclats')
    return errors


def goal_json(goal):
    kind = goal[0]
    if kind == 'item':
        return {'type': 'item', 'item': goal[1], 'count': goal[2] if len(goal) > 2 else 1}
    if kind == 'check':
        return {'type': 'checkbox'}
    if kind == 'advancement':
        return {'type': 'advancement', 'advancement': goal[1]}
    raise SystemExit(f'objectif non géré : {kind}')


def text(pair):
    return {'fr_fr': pair[0], 'en_us': pair[1]}


def documents(chapters):
    docs = {}
    for c in chapters:
        base = f"chapters/{c['id']}"
        docs[f'{base}/chapter.json'] = {
            'id': c['id'], 'title': text(c['title']), 'description': text(c['text']), 'icon': {'item': c['icon']},
            'group': c['group'], 'act': 0, 'order': c['order']}
        for q in c['quests']:
            cents, xp, shape, size = TIERS[q['tier']]
            d = {'id': q['id'], 'title': text(q['title']), 'description': text(q['text']),
                 'icon': {'item': q['icon']}, 'x': q['x'], 'y': q['y'], 'shape': shape, 'size': size,
                 'objectives': [goal_json(g) for g in q['goals']],
                 'rewards': [{'type': 'eclats', 'cents': cents * 100}, {'type': 'xp', 'points': xp}]
                 + [{'type': 'item', 'item': i, 'count': n} for i, n in q['gifts']]}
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
    with open(MANIFEST, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(new, f, indent=1, sort_keys=True)
    print(f'{len(new)} fichiers écrits')


def preview(chapters):
    from PIL import Image, ImageDraw, ImageFont
    out = os.path.join(HERE, 'apercu')
    os.makedirs(out, exist_ok=True)
    font = ImageFont.truetype('arial.ttf', 11)
    for c in chapters:
        cell = 60
        xs, ys = [q['x'] for q in c['quests']], [q['y'] for q in c['quests']]
        pos = {q['id']: ((q['x'] - min(xs) + 1) * cell, (q['y'] - min(ys) + 1) * cell) for q in c['quests']}
        im = Image.new('RGB', (int((max(xs) - min(xs) + 2) * cell), int((max(ys) - min(ys) + 2) * cell)), '#14161c')
        d = ImageDraw.Draw(im)
        for q in c['quests']:
            for a in q['after']:
                if a in pos:
                    d.line([pos[a], pos[q['id']]], fill='#6b7280', width=2)
        for q in c['quests']:
            x, y = pos[q['id']]
            r = TIERS[q['tier']][3] * 20
            d.ellipse([x - r, y - r, x + r, y + r], fill='#1D9E75', outline='#ff7a45', width=2)
            d.text((x, y + r + 2), q['title'][0][:22], font=font, fill='#e5e7eb', anchor='ma')
        im.save(os.path.join(out, c['id'] + '.png'))
        print('aperçu', c['id'], im.size)


if __name__ == '__main__':
    chapters, sources = load_sheets()
    problems = check(chapters, sources)
    for p in problems:
        print('ERREUR', p)
    if '--apercu' in sys.argv:
        preview(chapters)
    if problems:
        sys.exit(1)
    if '--check' not in sys.argv:
        write(chapters)
