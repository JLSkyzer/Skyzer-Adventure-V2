# Cosmétiques

Notice réécrite par le mod à chaque démarrage.

Un seul fichier lu : `cosmetics.json`. Recharger : `/skz contracts rebuild` (OP ou console).

`cosmetics` : liste de

| champ | valeurs |
|---|---|
| `id` | `[a-z0-9_]`, 1 à 48, unique |
| `type` | `particle` ou `frame` |
| `name` | `{"fr_fr","en_us"}` ou clé de traduction |
| `particle` | (particle, requis) id d'une particule sans option, ex. `minecraft:end_rod` |
| `count` | (particle) 1 à 10, défaut 2 |
| `css` | (frame, requis) `frame-seve`, `frame-engrenage` ou `frame-etoiles` |

<!-- test: cosmetics -->
```json
{ "cosmetics": [
  { "id": "aura_exemple", "type": "particle", "particle": "minecraft:end_rod", "count": 2,
    "name": { "fr_fr": "Aura", "en_us": "Aura" } },
  { "id": "cadre_exemple", "type": "frame", "css": "frame-seve", "name": { "fr_fr": "Cadre", "en_us": "Frame" } }
] }
```

Pièges : un cadre `css` inconnu est ignoré (avertissement) ; un autre `type` ou un id en double fait refuser le
fichier.

## English summary

`cosmetics.json` only: particle auras or avatar frames (three built-in frame styles). Reload:
`/skz contracts rebuild`.
