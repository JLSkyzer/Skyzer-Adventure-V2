# Taverne

Notice réécrite par le mod à chaque démarrage.

Ce dossier ne contient que `rumeurs_lore.json`. La carte des boissons et plats est `../taverne.json`, à côté.

## rumeurs_lore.json

Liste de rumeurs `{"fr_fr": "…", "en_us": "…"}` (400 caractères au plus par langue, sinon la langue est ignorée).
Le Tableau des rumeurs en tire 3 par jour : un changement se voit au tirage suivant (lendemain) ou après
redémarrage. Aucune commande.

<!-- test: rumors -->
```json
[ { "fr_fr": "On dit que le puits chante la nuit.", "en_us": "They say the well sings at night." } ]
```

## ../taverne.json (relu à chaque ouverture de la taverne, aucune commande)

`entries` : 40 au plus.

| champ | requis | valeurs | défaut |
|---|---|---|---|
| `id` | oui | `[a-z0-9_]`, 1 à 32, unique | |
| `name` | oui | `{"fr_fr","en_us"}` | |
| `priceCents` | oui | centimes, 0 ou plus | |
| `kind` | non | `drink` ou `meal` | `drink` |
| `nutrition` | non | entier | 2 |
| `saturation` | non | nombre | 0.3 |
| `effects` | non | `effect` (id), `amplifier` (défaut 0), `durationTicks` (requis, 20 = 1 s) | aucun |

Un effet n'est admis que s'il existe en potion vanilla, jamais plus fort ni plus long qu'elle, et jamais plus long
que `tavernMaxEffectTicks` (configuration serveur, 1200). Sinon l'entrée n'est pas vendue (journal).

<!-- test: taverne -->
```json
{
  "entries": [
    { "id": "cidre", "name": { "fr_fr": "Cidre", "en_us": "Cider" }, "priceCents": 300,
      "effects": [ { "effect": "minecraft:speed", "durationTicks": 600 } ] }
  ]
}
```

## English summary

`rumeurs_lore.json`: list of `{fr_fr, en_us}`, three drawn per day. `../taverne.json`: menu, re-read on each
opening; effects must not exceed vanilla potions.
