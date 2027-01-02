# Configuration de `skyzer_beyond` — conception

Date : 2027-01-02. Auteur : Claude, à partir des réponses de Killian. Statut : **à valider**.

Repères : **[Killian]** = décidé par lui ; **[Claude]** = choix de l'agent, à corriger s'il le faut.

## 1. Intention

Remplir tout `config/skyzer_beyond/` pour que le pack ait une progression « moyen à difficile » **[Killian]**,
guidée par un grand livre de quêtes, avec une économie qui tient sur un serveur.

Le mod est documenté par les `LISEZMOI.md` de chaque sous-dossier : ils font autorité sur les formats.

## 2. Ordre des chantiers **[Killian]**

1. Économie : gains, prix du Comptoir, échelle des récompenses.
2. Contrats, titres, cosmétiques, blasons, Codex, kits, récompense de connexion.
3. Quêtes (générateur, simulateur, Create comme chapitre témoin, puis le reste).
4. Textes : accueil, taverne, Cité Figée.

Les dossiers `warps/`, `space/`, `schem/`, `loading/` ne contiennent qu'une notice : lus au chantier 4, remplis
seulement si un contenu a un sens. Les chantiers 2 et 4 auront leurs propres questions avant d'être faits.

## 3. Économie

### 3.1 Décisions **[Killian]**
- La vente au Comptoir est un **appoint** ; contrats et exploration restent la vraie source.
- Un gros achat (fragments de netherite, 350 Éclats) doit se payer en **quelques heures** de jeu.
- Catalogue d'environ **150 articles**, débloqués par palier de réputation ; rien qui saute une étape clé.
- Les quêtes versent **environ 10 000 Éclats** par joueur sur toute l'aventure.

### 3.2 Sources de revenu
| Source | Cible |
|---|---|
| Contrats (jour + semaine, difficulté moyenne) | ~310 Éclats/jour : valeurs actuelles **gardées** **[Claude]** |
| Connexion quotidienne | 1 à 20 Éclats/jour : gardée **[Claude]** |
| Vente au Comptoir | **100 Éclats/jour au maximum**, tous articles confondus **[Claude]** |
| Quêtes uniques | ~10 000 au total |
| Quêtes répétables | 2 à 10 Éclats, délai 24 h, ≤ 50 Éclats/jour au total **[Claude]** |

### 3.3 Règles de la vente **[Claude]**
La limite du mod est **par article** et par jour ; il n'y a pas de plafond global. Donc :
- peu d'articles rachetés (une quinzaine), chacun avec `market.dailySellLimit` ;
- la somme sur tous les articles de `sellPrice × limite` reste ≤ 100 Éclats : un script le vérifie ;
- la limite par défaut du serveur (256) passe à 64 ;
- un article acheté et revendu rapporte au plus 40 % de son prix d'achat.

Écarté : ajouter au mod un plafond global de vente par joueur. Plus robuste, mais code et tests en plus ;
à reprendre si le serveur montre des abus.

### 3.4 Catalogue **[Claude]**
Catégories : les quatre actuelles (matériaux, magie, technologie, espace) plus agriculture et exploration.

| Palier de réputation | Fourchette de prix (Éclats) | Contenu |
|---|---|---|
| 0 | 0,5 à 10 | matériaux de base, graines |
| 1 | 5 à 30 | composants courants |
| 2 | 20 à 120 | composants avancés |
| 3 | 80 à 400 | pièces rares |
| 4 | 300 à 1 000 | pièces de fin, en quantité très limitée |

Tout article de palier 1 ou plus a une `dailyLimit`. Les objets qui marquent une étape de quête (mécanisme de
précision, terrasteel…) ne sont **pas en vente** : les quêtes les valident par possession (voir 4.5), les
acheter sauterait l'étape. Ceux déjà au catalogue en sont retirés. Le simulateur le vérifie.

### 3.5 Puits
Coûts existants gardés : Équipage 500, chunk de domaine 100 (+5 % par chunk), entretien 5, Messagers.

### 3.6 Livraison
- `config/skyzer_beyond/shop/`, `daily_rewards.json`, `contracts/`.
- Les réglages serveur (limite de vente) vont dans `defaultconfigs/skyzer_beyond-server.toml` : un monde
  existant garde son `serverconfig`.

## 4. Quêtes

### 4.1 Décisions **[Killian]**
- Environ **1 500 quêtes**, presque tous les mods.
- Rangement : trois **Actes** (histoire et progression) + groupes thématiques, un chapitre par mod ou famille.
- Logique de chaîne partout : un objet ou une machine → ce qu'il permet → la suite, avec les prérequis croisés
  (« il te faut aussi telle machine »).
- Textes : **guide + touche de lore**, en français et en anglais.
- Récompenses **sobres**. Validation par **fabrication ou possession** ; quelques livraisons répétables.
- Les 36 quêtes de démonstration sont **réécrites de zéro**.
- Contenus annexes : paliers répétables, défis et secrets, construction et déco, vie du serveur.
- Aussi : biomes, mobs, dimensions, distances, énergie.
- La page des quêtes doit être **belle, logique et bien rangée**.
- Le mod peut être modifié.

### 4.2 Approches
| | Principe | Pour / contre |
|---|---|---|
| **A, choisie** | Fiches écrites à la main par mod, générateur Python | Logique pensée, rééquilibrage central ; outil à construire |
| B | 1 500 JSON écrits un par un | Pas d'outil ; incohérences, retouches pénibles |
| C | Génération depuis les recettes | Rapide ; « fabrique X » répété, sans logique |

### 4.3 Groupes **[Claude]**
Actes I, II, III ; Technologie ; Magie ; Exploration ; Combat ; Vie (cuisine, élevage, serveur) ;
Construction ; Défis.

### 4.4 Récompenses **[Claude]**
| Quête | Éclats | Nombre visé |
|---|---|---|
| Petite étape | 2 | ~900 |
| Étape notable | 5 | ~420 |
| Palier | 20 | ~130 |
| Fin de chaîne | 100 | ~35 |

Total ≈ 10 000. En plus : XP, parfois un objet utile à l'étape suivante, des caches aux fins de chaîne, des
fragments du Codex, titres et réputation.

### 4.5 Objectifs **[Claude]**
- Règle générale : `item` (posséder). `craft` **ne voit que l'établi et le four** (code du mod, 0.2.0) : une
  fabrication Create, Mekanism ou Botania ne serait jamais comptée. `craft` reste réservé aux objets d'établi
  où le geste compte. `consume` seulement pour les livraisons.
- Conséquence acceptée : un objet reçu d'un autre joueur (échange, Étal) valide aussi la quête.
- Exploration : `visit_biome`, `visit_dimension`, `visit_structure`. Distance : `stat` (marche, élytres…).
- Combat : `kill`. Énergie : `energy` (énergie **portée** : le moteur ne mesure pas une production).
- Si un besoin réel ne tient pas dans ces types, on étend le mod.

### 4.6 Outils
Dans `.pourclaude/quetes/` : fiches, générateur, simulateur, aperçu. Les JSON générés vont dans
`config/skyzer_beyond/chronicles/` et **les fiches en sont la source** : une retouche faite dans l'éditeur en
jeu serait écrasée à la génération suivante (le générateur la détecte et s'arrête).

Les identifiants de quête sont stables (`<chapitre>_<sujet>`) : les renommer efface la progression.

Le **simulateur** vérifie, sans lancer le jeu :
- chaque objet, entité, biome, structure, dimension existe (dump du pack et jars) ;
- chaque objet demandé est obtenable : une recette dont les ingrédients sont obtenables, ou une source déclarée
  (monde, butin, mob, échange) ;
- les prérequis d'une quête couvrent les machines qu'exige sa recette ;
- aucune quête inaccessible, aucun cycle, aucun chevauchement à l'écran ;
- textes FR et EN présents et sous 2 000 caractères ; total d'Éclats conforme à 4.4.

Le **simulateur ne remplace pas le jeu** : le dump ne dit pas tout (recettes propres à certaines machines,
objets désactivés par un mod). D'où le chapitre témoin.

L'**aperçu** est une page HTML qui dessine chaque chapitre comme le livre, pour juger la mise en page.

### 4.7 Déroulé
1. Outils + chapitre **Create** → Killian teste en jeu. Rien d'autre n'est écrit avant son retour.
2. Technologie, puis Magie, Exploration, Combat, Vie, Construction, Défis : fiches réparties entre des
   sous-agents (un par famille) avec le même guide de style, relues par l'agent principal.
3. Les Actes en dernier : ils relient les chapitres existants.

Coût : la phase 2 consomme nettement plus de tokens qu'un travail solo (**à confirmer par Killian**).

Un besoin qui touche le mod (objectif, affichage) est confié à la session du mod, comme pour la 0.2.0
**[Claude]** ; l'agent des configs ne modifie pas son dépôt en parallèle.

## 5. Buts, non-buts, échecs
- Buts : un joueur sait toujours quoi faire ensuite et pourquoi ; l'argent garde de la valeur.
- Non-buts : verrouiller des mods ou des dimensions (« guidé, pas bloquant ») ; une quête par bloc décoratif.
- Échecs : des « fabrique X » en série ; une quête impossible ; une ferme qui rend les contrats inutiles.

## 6. Contraintes
- Instance : Minecraft 1.20.1, Forge 47.4.20 ; règles du `CLAUDE.md` du pack (ne committer que ses fichiers).
- Mod : `skyzer_beyond` 0.2.0 (10 000 quêtes sans coupure, annoncé par son commit ; non vérifié en jeu ici).
- `visit_structure`, `visit_biome` : les listes viennent des jars, le dump n'en contient pas.
