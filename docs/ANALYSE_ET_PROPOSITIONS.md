# Skyzer Adventure V2 — analyse du pack et propositions

Analyse faite le 2026-12-09 sur l'instance `C:\Users\killi\curseforge\minecraft\Instances\Skyzer Adventure V2`
(lecture des jars, de `minecraftinstance.json`, `config/`, `defaultconfigs/`, `kubejs/`, `logs/latest.log`,
`crash-reports/`). **[V]** = vérifié dans les fichiers ; **[S]** = supposé, à confirmer en jeu.

---

## 1. État du pack

- **Minecraft 1.20.1, Forge 47.4.20** [V] (`minecraftinstance.json`, `logs/latest.log`).
- **323 jars actifs** dans `mods/` (+ `chunksending` désactivé) [V].
- Identité annoncée (`.pourclaude/CURSEFORGE_DESCRIPTION.md`, `banner.svg`) : *ressusciter une civilisation
  perdue qui maîtrisait magie et technologie*, en 3 actes — Éveil magique (Botania, Mystical Agriculture,
  Apotheosis), Révolution technologique (Create, Mekanism, IE), Fusion parfaite (Ad Astra, espace).
- Identité **réelle** secondaire, très forte : **militaire et véhicules** (TaCZ + Turrets, MTS avec 7 packs,
  Ultimate Car, MTR, Create Big Cannons, Fracture Point, MFFS, SecurityCraft) [V pour la liste].

### Grandes familles [V]
| Famille | Mods principaux |
|---|---|
| Tech | Create 6.0.8 + ~20 addons, Mekanism (+Gen, Tools), Immersive Engineering + Petroleum, AE2 15.4.12 (+wtlib, Mekanistics, ae2ct, InfinityBooster, AppliedTaCZ, Applied Kinetics), PackagedAuto, Electrodynamics + Nuclear Science, Flux Networks, Cyclic, Modular Routers, OC2R, Little Logistics |
| Magie | Botania, Mystical Agriculture (+Agradditions), Electroblob's Wizardry Redux, Apotheosis (+Attributes), Enhanced Enchanting |
| Exploration | Ad Astra, Deeper and Darker, BoP, Oh The Biomes We've Gone, When Dungeons Arise, Dungeons Enhanced, Dungeon Crawl, Epic Structures, Explorify, Fossils & Archeology, Lootr, Waystones |
| Mobs | Alex's Mobs, Mowzie's, Mutant Monsters, Born in Chaos, Illager Invasion, 3 mods de zombies, Enhanced AI, Scaling Health |
| Véhicules / armes | MTS (OCP, OAmP, CMA, ZD, Trin, IAV, SaltyFish), Ultimate Car, MTR + JCM, TaCZ (+Turrets, Kill Feed), Big Cannons |
| Déco | Macaw's (12), Refurbished Furniture, BiblioCraft, Supplementaries, Blocks You Need, FramedBlocks, Chipped, Rechiseled, Quark |
| Serveur | FTB Chunks / Teams (+compat), Simple Voice Chat, CustomNPCs (portage non officiel), KubeJS 2001.6.5, ServerTabInfo |
| Perf | Embeddium + Rubidium Extra, Oculus, ModernFix, FerriteCore, ImmediatelyFast, EntityCulling, Starlight, Krypton, ServerCore, TT20, Dimensional Threading, ThreadTweak |

---

## 2. Ce que le mod maison remplace ou recoupe

| Fonction voulue | Dans le pack aujourd'hui | Conséquence |
|---|---|---|
| Quêtes | **Aucun mod** [V]. Restes : 17 chapitres `config/ftbquests/quests/chapters/*.snbt` (bienvenue, create, botania, mekanism, ad_astra…) | Le fil conducteur annoncé n'existe plus en jeu. Les `.snbt` servent de **contenu de départ** à importer. |
| Essentials | Aucun [V]. Restes `defaultconfigs/ftbessentials*.snbt` | Rien à désinstaller. |
| Économie, shop, trade, login | Aucun [V]. CustomNPCs peut faire des marchands [S] | Le mod est seul sur ce terrain ; décider si CustomNPCs garde un rôle commercial. |
| Écran de chargement / accueil | FancyMenu et Drippy **absents** ; restes `fancymenu_data/`, `config/drippyloadingscreen/`, Konkrete et Melody (libs de FancyMenu) installés seuls [V] | Retirer Konkrete/Melody s'ils ne servent qu'à FancyMenu [S, à vérifier]. |
| F3 | Pas de BetterF3 [V] | Pas de doublon. |
| Émetteur AE2 | AE2 a déjà son **Level Emitter** (item + quantité + supérieur/inférieur → redstone) [S, connaissance d'AE2] | Le bloc prévu doit apporter **plus** que le Level Emitter, sinon il est inutile (voir §4). |
| Stockage cible des terminaux | Sophisticated Storage 1.5.28, AE2, OC2R 2.2.13 présents [V] | Intégration par `IItemHandler` (capability Forge) : couvre tous ces stockages sans dépendance dure. |

---

## 3. Modifications proposées sur le pack existant

### 3.1 Nettoyage (sans risque)
1. **Restes de versions antérieures** [V] : `defaultconfigs/` contient des configs de mods absents
   (journeymap-server, valkyrienskies, vsch*, trackwork, createpropulsion, pehkui, waterframes, zpl/zps,
   `skyzerbeyondenhanced-server.toml`, ftbessentials, ftbquests). Dossiers orphelins : `journeymap/`,
   `XaeroWaypoints_BACKUP240807/`, `rustforgex/`, `rfx-essai/`, `fancymenu_data/`, `config/drippyloadingscreen/`.
2. **Description et bannière fausses** [V] : elles citent FTB Quests, JourneyMap, Twilight Forest, Blue Skies,
   Undergarden, Integrated Dynamics, Animal Garden, Dataplanets, Cosmos, Biomes We've Gone — tous absents.
   À réécrire quand le mod maison existera (il deviendra le pilier « Quêtes & Progression »).

### 3.2 Recettes et données cassées (`logs/latest.log`) [V]
- ~434 recettes JEI « broken recipe » (tacz 200, electrodynamics 180, tacz_turrets 30, nuclearscience 23).
- Recettes avec item inconnu : `create:*/compat/biomeswevegone/*`, create_radar, create_better_motors,
  pamhc2foodcore, bibliocraft `soul_fancy_*_lantern` (demande `buzzier_bees`).
- `mekanism:crushing/venus_sandstone_to_venus_sand` : tag `forge:sandstone/venus_sandstone` vide.
- Tag `enhanced_enchanting:deleted_mod_element` injecté dans `minecraft:damage` / `minecraft:blocks`.
- → Un script KubeJS `server_scripts/fixes/` qui retire les recettes mortes et complète les tags. Sinon le
  générateur de quêtes et le shop risquent de proposer des objets incraftables.

### 3.3 Redondances à trancher [V liste, S avis]
- **Zombies** : Egg's Zombies, Zombie Variants, Zombie Awareness → en garder un ou deux.
- **Tooltips** : obscure, clean, great_scrollable, tagtooltips → un ou deux suffisent.
- **Ultimine** : FTB Ultimine + Create Ultimine.
- **Véhicules** : MTS ×7 packs + Ultimate Car + MTR + trains Create. Beaucoup de contenu, beaucoup d'erreurs
  MTS dans le log (`roller2`, modèles OBJ manquants pour OAmP et CMA).
- **Mobilier** : Macaw's, Refurbished, BiblioCraft, Supplementaries, BYN → cohérent pour un serveur RP,
  mais lourd.

### 3.4 Préparer le futur serveur
- **Threading à risque** [S] : Dimensional Threading + ThreadTweak + Threaded Trains + ServerCore + TT20 ensemble.
  Le log montre `mixin.bugfix.chunk_deadlock overriden (by mods [dimthread]) to 'false'` [V]. À tester sous
  charge avant l'ouverture ; Dimensional Threading est le premier suspect en cas de blocage.
- **Mods client uniquement** à retirer du serveur [S] : Oculus, Embeddium, Rubidium Extra, ImmediatelyFast,
  EntityCulling, ETF/EMF, CullLeaves, BetterFpsDist, Brute Force Culling, GpuShift, gpumemleakfix, Flerovium,
  WI-Zoom, Controlling, Searchables, Neat, mods de tooltips, XaeroPlus, SmoothBoot, ModelFix, DefaultOptions.
- **Sécurité en mode offline** :
  - MCEF / WebDisplays : un écran qui charge n'importe quelle URL sur un serveur public est un vecteur
    d'abus (pages choquantes, IP des joueurs). À encadrer par permission ou retirer [S].
  - OC2R : `oc2rnet.dll` est natif Windows [V] ; un serveur Linux n'aura pas le réseau OC2R [S].
  - MaoPhone est une version « trial » [V].
  - **UUID offline** : en mode offline, l'UUID est dérivé du pseudo. Un joueur qui change de pseudo perd
    tout (FTB Teams, Waystones, Corpse, CustomNPCs, nos données). `Steve` et `steve` sont deux joueurs
    différents. → Le login du mod doit **verrouiller le pseudo** (casse comprise) et refuser les doublons de casse.
- **Crash récent** [V] : `CustomNPCs MixinJEIEventHandler` incompatible avec JEI 15.75 (crash du 2026-12-02).
  Le portage non officiel de CustomNPCs reste un point fragile.

---

## 4. Retour sur les idées de Killian

| Idée | Avis |
|---|---|
| Login / mot de passe | Indispensable en offline. Doit se faire **avant** l'entrée en jeu (joueur gelé, invisible, invulnérable, sans inventaire visible) et verrouiller le pseudo. Hash fort (PBKDF2/Argon2 + sel), jamais en clair. |
| Quêtes type FTB | Le gros morceau. Importer les 17 `.snbt` existants. Éditeur **en jeu** (le serveur web embarqué de skyzerfusioncore 1.12.2 est à ne pas reprendre). |
| Commandes type Essentials | Toutes soumises à des nœuds `skyzer.command.*` via **Erinium Rank Renewed**. |
| Économie physique + numérique, ATM | Une seule monnaie, deux formes : billets/pièces (objets) ↔ solde (compte). L'ATM convertit. Prévoir un **journal des transactions** (anti-duplication, litiges). |
| Admin shop physique + drones | Idée forte et visible. **Point technique clé** : un drone « toujours chargé » ne doit pas forcer le chargement des chunks qu'il survole (coût énorme). Proposition : le trajet est **simulé côté serveur** (position calculée à partir du temps), l'entité visible n'existe que là où des chunks sont déjà chargés. Le joueur voit la même chose, le serveur ne paie rien. |
| Terminaux auto (redstone, stockage, OC2R) | Via capability `IItemHandler` (AE2, Sophisticated, coffres, câbles) + périphérique OC2R optionnel. |
| Trade joueur | Fenêtre à double validation + délai anti-arnaque quand une offre change. |
| Distributeur de vente | Le pendant joueur de l'admin shop. Revenus versés même vendeur déconnecté. |
| Chargement / accueil / F3 | Reprendre la **technique** de OneForAllSurvival (jar de service `ImmediateWindowProvider`, `ScreenEvent.Opening`, `CustomizeGuiOverlayEvent.DebugText` en LOWEST), avec des animations d'images (pas de rendu 3D). |
| Bloc AE2 émetteur | Le Level Emitter d'AE2 fait déjà « item + quantité + > ou < → redstone ». Pour exister, le nôtre doit apporter : modèle 3D, opérateur `=`, **plusieurs conditions** (ET/OU), affichage de la quantité sur le bloc, signal analogique proportionnel (0-15). |
| Quêtes journalières / hebdo générées | Très bonne rétention. Le générateur doit valider chaque cible (craftable ou obtenable, pas « creative », mob qui apparaît vraiment, biome présent dans le monde). La sortie de `/dumpcontent` (`.pourclaude/dumpcontent/`) est une base pour construire et tester ce filtre. |

---

## 5. Propositions de gameplay unique (durable)

Tout s'accroche au lore (voir `LORE_ET_DA.md`) : *les joueurs reconstruisent la civilisation Skyzer*.

1. **Les Grands Ouvrages (objectifs communautaires)** — Des monuments en ruine (structures du mod, ou posées
   par le staff) que **tout le serveur** restaure en y déposant des ressources par paliers. Chaque palier
   achevé débloque pour tous : un nouveau rayon de l'admin shop, un nouveau pool de quêtes, un bonus serveur.
   C'est le moteur de long terme : le serveur avance ensemble, saison après saison.
2. **Réputation auprès des trois Ordres** — Ordre de la Sève (magie), Ordre de l'Engrenage (tech), Ordre des
   Étoiles (espace / exploration). Les contrats journaliers / hebdo donnent de la réputation à un Ordre ; les
   paliers ouvrent des articles réservés, des titres (préfixes via Erinium Rank) et des cosmétiques.
3. **Marché vivant** — Les prix de **rachat** de l'admin shop baissent quand le serveur vend beaucoup d'un même
   objet, et remontent lentement (anti-ferme, stabilise l'économie). Taxes configurables sur les ventes entre
   joueurs = puits de monnaie.
4. **Ordres d'achat joueurs** — « J'achète 2 000 lingots de cuivre à 3 ⟡ pièce » : la somme est bloquée, n'importe
   quel joueur peut honorer l'ordre en partie ou en totalité. Complète le distributeur (qui, lui, vend).
5. **Courrier (boîte aux lettres)** — Indispensable pour un serveur : récompenses, ventes, livraisons et trades
   arrivent dans une boîte même si le joueur est hors ligne ou que son inventaire est plein.
6. **Drones améliorables** — Vitesse, capacité de soute, autonomie. Progression visible, se fabriquent avec la
   tech du pack (Create puis Mekanism).
7. **Codex des Skyzer** — Fragments de lore cachés dans les coffres des structures (loot modifier, compatible
   Lootr). Les rassembler débloque des pages d'histoire, puis une récompense (plan de drone, cosmétique).
8. **Récompense de connexion** — Série de jours consécutifs ; tient les joueurs sans être punitif.

Ces propositions sont à valider une par une : voir les questions posées dans la session de rédaction du cahier
des charges.
