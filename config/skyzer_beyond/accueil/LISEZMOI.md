# Écran d'accueil

Notice réécrite par le mod à chaque démarrage.

Un fichier par langue : `accueil.<langue>.json` (`accueil.fr_fr.json`, `accueil.en_us.json`). Langue du joueur,
sinon `en_us`. Relu à chaque ouverture de l'écran : **aucune commande**. Le staff peut aussi l'éditer dans l'écran.

| champ | valeurs |
|---|---|
| `title` | texte |
| `sections` | 12 au plus : `id`, `title`, `body` (`\n` pour aller à la ligne) |
| `links` | 8 au plus : `label`, `url` (**`https://` obligatoire**) |

Textes de 4 000 caractères au plus, fichier de 32 Kio au plus. Champs absents : vides.

<!-- test: welcome -->
```json
{
  "title": "Bienvenue",
  "sections": [ { "id": "regles", "title": "Règles", "body": "1. Respect.\n2. Pas de triche." } ],
  "links": [ { "label": "Site", "url": "https://example.org" } ]
}
```

Piège : un fichier invalide (ou un lien en `http://`) est refusé ; l'ancienne page reste jusqu'au redémarrage.

## English summary

One file per language, `accueil.<lang>.json`, read at each opening (no reload command). Links must be `https://`.
