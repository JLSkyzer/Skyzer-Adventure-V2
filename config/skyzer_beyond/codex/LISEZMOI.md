# Codex (collections de fragments)

Notice réécrite par le mod à chaque démarrage.

Un fichier `<id>.json` par collection (128 au plus), nom = `id`. Recharger : `/skz codex reload` (OP ou console ;
relit aussi `../codex_loot.json` et `../daily_rewards.json`, décrits dans `../LISEZMOI.txt`).

**Tout champ inconnu fait refuser la collection** (fichier gardé, erreur au journal).

Textes : `{"fr_fr": "…", "en_us": "…"}` ou une clé de traduction (`"ma.cle"`). Une chaîne seule est une clé.

| champ | requis | valeurs |
|---|---|---|
| `id` | oui | `[a-z0-9_]`, 1 à 48, = nom du fichier |
| `title` | oui | texte, 96 caractères au plus |
| `theme` | oui | `seve`, `engrenage`, `etoiles`, `neutre` |
| `fragments` | oui | 1 à 64 `{ "title", "text" }` (96 / 2000 caractères) |
| `own_doubles_only` | non | `true` : l'échange de trois doubles n'accepte que ceux de cette collection (défaut `false`) |
| `rewards.lore_pages` | oui | 1 à 16 `{ "title", "text" }` |
| `rewards.title` / `rewards.cosmetic` | au moins un | id de `titles/` ou de `cosmetics/` |
| `rewards.plan` | oui | `item` (`namespace:id`, doit exister), `count` (1 à 64, défaut 1), `nbt` (SNBT, facultatif) |
| `rewards.eclats` / `rewards.xp` | au moins un > 0 | centimes (défaut 0) / points d'XP (0 à 1000000, défaut 0) |
| `rewards.extra` | non | 0 à 16 récompenses (types dans `../chronicles/LISEZMOI.md`) |

<!-- test: codex -->
```json
{
  "id": "exemple",
  "title": { "fr_fr": "Exemple", "en_us": "Example" },
  "theme": "neutre",
  "fragments": [
    { "title": { "fr_fr": "Page 1", "en_us": "Page 1" }, "text": { "fr_fr": "…", "en_us": "…" } }
  ],
  "rewards": {
    "lore_pages": [
      { "title": { "fr_fr": "Fin", "en_us": "End" }, "text": { "fr_fr": "…", "en_us": "…" } }
    ],
    "title": "allie_seve",
    "plan": { "item": "minecraft:compass", "count": 1 },
    "eclats": 1000
  }
}
```

Pièges : les fragments sont repérés par leur **rang** (ajoutez à la fin, ne réordonnez pas une collection déjà en
jeu) ; une collection ne tombe dans les coffres que si `codex_loot.json` la cite.

## English summary

One JSON per collection, file name = `id`, unknown fields rejected. A title or cosmetic, a plan item and eclats or
xp are required. Reload: `/skz codex reload`. Add fragments at the end only. Loot rules: `codex_loot.json`.
