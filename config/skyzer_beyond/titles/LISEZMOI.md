# Titres

Notice réécrite par le mod à chaque démarrage.

`titles.json` (titres du serveur) et `titles_codex.json` (titres du Codex) ; seuls ces deux noms sont lus. Pour un
même id, `titles.json` l'emporte. Recharger : `/skz contracts rebuild` (OP ou console).

`titles` : liste de `id` (`[a-z0-9_]`, 1 à 48), `text` (`{"fr_fr","en_us"}` ou clé de traduction), `color`
(`#RRGGBB`, défaut `#ffffff`).

<!-- test: titles -->
```json
{ "titles": [ { "id": "batisseur", "text": { "fr_fr": "Bâtisseur", "en_us": "Builder" }, "color": "#fbbf24" } ] }
```

Pièges : deux fois le même id dans un fichier le fait refuser en entier ; un titre se débloque par une récompense
`{"type": "title", "id": "..."}` ou un palier de `contracts/reputation.json` ; renommer un id retire le titre à
ceux qui l'ont.

## English summary

Two fixed files, list of `{id, text, color}`; `titles.json` wins over `titles_codex.json`. Reload:
`/skz contracts rebuild`. Do not rename ids already unlocked by players.
