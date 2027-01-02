"""Écriture des fiches. Textes : paires (français, anglais)."""


def chapter(id, order, icon, title, text, quests, grid, prefix, group='technologie'):
    """grid : une ligne de texte par rangée, ids sans préfixe, « . » pour une case vide."""
    spots = {}
    for row, line in enumerate(grid.strip().split('\n')):
        for col, name in enumerate(line.split()):
            if name != '.':
                spots[prefix + name] = (col, row)
    if set(spots) != {q['id'] for q in quests}:
        raise SystemExit(f"{id} : grille et quêtes différentes : {set(spots) ^ {q['id'] for q in quests}}")
    for q in quests:
        col, row = spots[q['id']]
        q['x'], q['y'] = col * 2, row * 2.5
    return {'id': id, 'order': order, 'icon': icon, 'group': group, 'title': title, 'text': text, 'quests': quests}


def quest(id, after, tier, goals, title, text, icon=None, gifts=(), any=False, sets_act=0):
    """tier : p petite, n notable, g palier, f fin de chaîne, r répétable (24 h).
    icon est obligatoire quand le premier objectif ne porte pas sur un objet."""
    if isinstance(goals, str):
        goals = [('item', goals, 1)]
    elif isinstance(goals, tuple):
        goals = [goals]
    if not icon:
        if goals[0][0] not in ('item', 'deliver'):
            raise SystemExit(f'{id} : icon obligatoire')
        icon = goals[0][1]
    return {'id': id, 'after': after.split() if isinstance(after, str) else after, 'tier': tier, 'goals': goals,
            'title': title, 'text': text, 'icon': icon, 'gifts': list(gifts), 'any': any,
            'sets_act': sets_act}
