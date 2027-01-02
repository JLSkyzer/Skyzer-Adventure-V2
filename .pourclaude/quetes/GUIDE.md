# Écrire une famille de quêtes

Modpack « Skyzer Adventure V2 » (Minecraft 1.20.1, Forge, ~309 jars). Le joueur lit ces quêtes dans le livre du mod
Skyzer Beyond. **Le chapitre témoin `fiches/create.py` a été validé en jeu : lisez-le, c'est le modèle.**

## Ce que Killian demande

- Des quêtes qui **s'enchaînent avec une logique** : « tu as fait cette machine ; avec, tu peux faire ceci et cela ;
  pour cela il te faut aussi telle autre machine ». Jamais une liste d'objets sans lien.
- Chaque description dit **comment obtenir** la chose, **à quoi elle sert**, et ce qu'elle ouvre. Un guide, avec une
  touche de lore (les Skyzer, les Comptoirs, le Règne de l'Engrenage, la Sève, les Étoiles) sans en abuser.
- Couvrir les mods de la famille en profondeur, sans remplissage (pas 16 couleurs du même bloc).
- Difficulté moyen-difficile. Français **et** anglais, français avec tous les accents.

## Sources de vérité (à vérifier, ne rien inventer)

- Objets : `../dumpcontent/<modid>/item.json` (id et nom affiché). `entities.json`, `biome.json`, `block.json`,
  `dimension.json`, `fluid.json` de même. Des dossiers du dump concernent des mods absents : le contrôle le voit.
- Recettes, tags, progrès, structures : dans les jars de `../../mods/`. Le dump des recettes est incomplet.
- Le fonctionnement d'un mod : ses fichiers de langue (`assets/<modid>/lang/`, tooltips, livres patchouli
  `assets|data/<modid>/patchouli_books/`). N'affirmez pas un usage que vous n'avez pas lu ou dont vous doutez.
- Lisez les jars avec Python (`zipfile`), scripts rangés hors du dépôt (dossier temporaire), lancés avec `python -I`.

## La fiche : `fiches/<famille>.py`

```python
from fiche import chapter, quest as q

SOURCES = ['mod:minerai']   # objets sans recette obtenables autrement (minerai, butin) ; commentez pourquoi

BASES = [
    q('xx_debut', '', 'p', ('check',), ('Titre', 'Title'), ('Texte', 'Text'), icon='mod:objet'),
    q('xx_four', 'xx_debut', 'n', 'mod:four', ('Le four', 'Furnace'), ('…', '…')),
    q('xx_lingot', 'xx_four', 'p', ('item', 'mod:lingot', 16), ('Lingots', 'Ingots'), ('…', '…')),
]

GRID_BASES = '''
xx_debut four lingot
'''                          # (ids SANS le préfixe ; « . » = case vide)

CHAPTERS = [chapter('famille_bases', 1, 'mod:four', ('Titre du chapitre', 'Title'), ('Une phrase.', 'One sentence.'),
                    BASES, GRID_BASES, 'xx_', group='technologie')]
```

- `q(id, après, palier, objectifs, (fr, en), (texte_fr, texte_en), icon=None, gifts=(), any=False)`.
  `après` : ids séparés par des espaces, **dans votre fiche** (les traits entre chapitres ne sont pas dessinés).
- Groupes : `technologie magie exploration combat vie construction defis`.
- `order` de chapitre : utilisez la plage qui vous est attribuée.
- Ids `[a-z0-9_]`, 48 au plus, avec votre préfixe. Ids de chapitre préfixés par la famille.

## Objectifs

`'mod:objet'` (posséder 1) · `('item', id, n)` · `('deliver', id, n)` (remis et retiré) · `('kill', entité, n)` ·
`('place', bloc, n)` · `('break', bloc, n)` · `('dimension', id)` · `('biome', id)` · `('structure', id)` ·
`('advancement', id)` · `('stat', 'minecraft:walk_one_cm', 100000)` · `('xp', niveau)` · `('energy', FE)` ·
`('fluid', id, mB)` · `('event', nom, n)` · `('check',)`. Plusieurs objectifs : une liste de ces tuples.
Hors `item`/`deliver`, `icon=` est obligatoire.

- `item` est la règle pour tout objet. N'utilisez jamais `craft` (il ignore les machines des mods).
- `event` (fonctions du mod Skyzer Beyond) : borne_used shop_sold shop_bought contract_done daily_claimed crew_joined
  domain_created codex_read ruin_found ruin_restored mini_boss_defeated guardian_defeated messenger_received
  stall_opened trade_done city_quarter city_boss.
- `check` : seulement pour une quête d'entrée de chapitre ou un savoir impossible à détecter.
- `advancement` : seulement si vous avez lu le fichier du progrès dans le jar.
- Distances : statistiques `minecraft:*_one_cm` (100000 = 1 km).

## Paliers (les récompenses suivent, ne les changez pas)

| palier | pour | part visée | Éclats |
|---|---|---|---|
| `p` | petite étape | ~62 % | 1,5 |
| `n` | étape notable | ~28 % | 3 |
| `g` | jalon du mod | ~8 % | 12 |
| `f` | fin d'une chaîne | ~2 % | 60 |
| `r` | répétable, 24 h (`deliver` seulement) | famille « vie » uniquement, 10 au plus | 5 |

`gifts=(('minecraft:bread', 8),)` : rare, petit, jamais un objet qui saute une étape.

## Mise en page (vérifiée avec le vrai code du livre)

- Colonnes = profondeur : une quête est **strictement à droite** de ses prérequis ; aucun trait ne traverse une quête.
- Chapitre lisible : **10 à 25 quêtes**, au plus 7 colonnes et 10 rangées. Toutes les quêtes reliées : une quête
  d'entrée (`check`) ou la première machine rassemble les branches.
- **Titre court : 22 caractères environ au plus**, sinon il est coupé. L'anglais n'est pas mesuré, même règle.

## Contrôle (obligatoire jusqu'à zéro erreur et zéro « VU »)

Depuis `.pourclaude/quetes/` :

```
python -I generer.py --only=<famille> --check
python -I generer.py --only=<famille> --check --apercu
```

« exige X, absent des prérequis » : la recette demande la machine X, qui a sa propre quête ; reliez-la.
« objet inobtenable » : aucune chaîne de recettes lue. Vérifiez dans le jar ; si l'objet s'obtient bien autrement
(minerai, butin, machine au format de recette propre), ajoutez-le à `SOURCES` avec la raison en commentaire,
sinon retirez la quête. Regardez une ou deux images `apercu/<chapitre>.png`.

## Interdits

Écrire ailleurs que `fiches/<famille>.py` (et `apercu/` par l'outil). Lancer `generer.py` sans `--check`. Toute
commande git. Lancer Minecraft. Lire `.env` ou `.webui_secret_key`. Si un outil est faux, dites-le au rapport au
lieu de le modifier.

## Rapport final (court)

Chapitres et nombre de quêtes, mods couverts et mods laissés de côté avec la raison, entrées de `SOURCES` dont vous
doutez, défauts des outils.
