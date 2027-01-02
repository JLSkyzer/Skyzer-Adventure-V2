# Comptoir (boutique)

Notice réécrite par le mod à chaque démarrage.

`categories.json` (les onglets) et `articles/*.json` (listes d'articles, noms de fichiers libres, lus par ordre
alphabétique). Recharger : `/skz shop reload` (OP ou console). L'éditeur en jeu (`/skz shop edit`) réécrit
`articles/<catégorie>.json` et `categories.json`.

## categories.json

`id` (requis, `[a-z0-9_.-]`, 1 à 48), `name` (`{"fr_fr","en_us"}`), `order` (défaut 0), `icon` (id d'objet, défaut
`minecraft:chest`).

<!-- test: categories -->
```json
[ { "id": "materiaux", "order": 1, "icon": "minecraft:iron_ingot", "name": { "fr_fr": "Matériaux", "en_us": "Materials" } } ]
```

## articles/*.json

Prix en **centimes** (100 = 1 Éclat).

| champ | requis | valeurs | défaut |
|---|---|---|---|
| `id` | oui | `[a-z0-9_.-]`, 1 à 48, unique dans tous les fichiers | |
| `item` | oui | id d'objet (inconnu : article écarté) | |
| `category` | oui | id d'une catégorie | |
| `buyPrice` | non | prix d'achat par le joueur ; absent : non achetable | absent |
| `sellPrice` | non | prix de rachat ; absent : non revendable ; plafonné au prix d'achat du même objet | absent |
| `match` | non | `strict` (id et NBT) ou `id` | `strict` |
| `nbt` | non | SNBT en chaîne | aucun |
| `stock` | non | stock de départ ; absent : illimité | illimité |
| `dailyLimit` | non | achats par joueur et par jour, 1 à 1000000 | aucune |
| `reputation` | non | `{"order": "seve", "tier": 2}` (ordres `seve`, `engrenage`, `etoiles` ; palier 0 à 10) | aucune |
| `order` | non | tri | 0 |
| `name`, `description` | non | `{"fr_fr","en_us"}` | vide |
| `acceptDamaged`, `acceptEnchanted` | non | racheter les objets abîmés / enchantés | `false` |
| `market` | non | `referenceVolume` (1 à 1000000000), `recoveryPercentPerHour` (1 à 100), `floorPercent` (0 à 100), `disabled` | réglage serveur |

<!-- test: articles -->
```json
[
  { "id": "fer", "item": "minecraft:iron_ingot", "category": "materiaux", "buyPrice": 250, "sellPrice": 80,
    "name": { "fr_fr": "Lingot de fer", "en_us": "Iron ingot" } }
]
```

Pièges : après le premier achat (ou `/skz shop stock`), le `stock` du fichier n'est plus relu : utilisez
`/skz shop stock <article> <n|unlimited>`. Un champ facultatif mal typé est en général remplacé sans erreur par son
défaut. Un fichier invalide est ignoré en entier ; un id en double garde le premier.

## English summary

`categories.json` plus any `articles/*.json`, prices in cents. Reload: `/skz shop reload`. File stock is only the
initial stock; use `/skz shop stock` afterwards.
