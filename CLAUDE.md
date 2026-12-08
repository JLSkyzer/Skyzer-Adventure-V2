# Skyzer Adventure V2 (« Skyzer: Adventures Beyond ») — instance du modpack

Modpack CurseForge de Killian (JLSkyzer), destiné à devenir un **serveur en mode offline**.
Ce dossier est l'**instance CurseForge** elle-même, versionnée sur
`https://github.com/JLSkyzer/Skyzer-Adventure-V2` (branche `master`).

## Stack
- Minecraft **1.20.1**, Forge **47.4.20** (lu dans `minecraftinstance.json`), Java 17
- ~323 mods dans `mods/` ; seuls `mods/_liste_fichiers.txt` est versionné (les `.jar` sont ignorés)
- Mods phares : Create (+~20 addons), Mekanism, AE2, Immersive Engineering, Botania, Mystical Agriculture,
  Apotheosis, Ad Astra, TaCZ, MTS/Immersive Vehicles, FTB Chunks/Teams, KubeJS, CustomNPCs, Embeddium + Oculus
- Mod maison en préparation : **Skyzer Adventure Beyond Mod** (dépend d'**Erinium Rank Renewed**,
  `D:\Mods Minecraft\erinium_rank_renewed`) — son cahier des charges vit dans son propre dossier projet

## Documents à lire
- `docs/LORE_ET_DA.md` — lore (les Skyzer, la Rupture, les Éveillés) et direction artistique (palette, formes,
  typo, style des GUI). **Tout contenu visuel ou textuel du pack ou du mod s'y conforme.**
- `docs/ANALYSE_ET_PROPOSITIONS.md` — état du pack, recettes cassées, redondances, risques serveur, propositions
- `.pourclaude/CURSEFORGE_DESCRIPTION.md` — description publique (contient des mods qui ne sont plus là : à corriger)
- `.pourclaude/dumpcontent/<modid>/` — export JSON (blocs, items, recettes, tags, loot, entités, biomes) produit
  par `/dumpcontent` (`kubejs/server_scripts/dumpcontent.js`). Référence des ids ; peut dater d'un état antérieur
  du pack, regénérer avant de s'y fier.
- `banner.svg` / `banner.png`, `branding/` — identité visuelle

## Arborescence utile
| Chemin | Contenu |
|---|---|
| `mods/` | jars (non versionnés) + `_liste_fichiers.txt` |
| `config/`, `defaultconfigs/` | configs (beaucoup de restes de mods retirés dans `defaultconfigs/`) |
| `config/ftbquests/quests/chapters/*.snbt` | 17 chapitres de quêtes **orphelins** (FTB Quests n'est plus installé), base pour le système de quêtes du mod maison |
| `kubejs/` | `server_scripts/respawn_immunity.js`, `server_scripts/dumpcontent.js`, correctif `ae_infinity_booster_rebind.js` (startup + client) |
| `logs/latest.log`, `crash-reports/` | diagnostics |
| `saves/` | mondes de test |

## Règles
- **Ne jamais lancer Minecraft sans suivre la procédure de verrou** de `C:\Users\killi\.claude\CLAUDE.md`
  (section « Lancements lourds partagés »). Plusieurs sessions lancent le jeu sur ce PC.
- Ne pas versionner : jars, `.env`, `.webui_secret_key`, `saves/`, `logs/`, `.mixin.out/` (bruit de build).
  `.env` et `.webui_secret_key` sont des secrets locaux : ne jamais les lire dans un rapport ni les commiter.
- Commiter **uniquement les fichiers qu'on a modifiés** : l'arbre de travail contient souvent des
  modifications sans rapport (`.mixin.out/`, `.pourclaude/dumpcontent/`).
- Ajouter, retirer ou mettre à jour un mod : mettre à jour `mods/_liste_fichiers.txt` et vérifier au lancement
  (`logs/latest.log` : erreurs de recettes, mixins, dépendances).
- Un mod **client uniquement** (rendu, shaders, tooltips, minimap…) ne doit pas finir dans le pack serveur.
- Les corrections de recettes / tags passent par KubeJS (`kubejs/server_scripts/`), un fichier par sujet.
- Textes visibles par les joueurs : en français et en anglais.
- Mode offline : l'UUID dépend du pseudo (casse comprise). Ne rien concevoir qui suppose un UUID Mojang stable.
- Base de connaissances `D:\BDC` : nombreuses notes Forge 47 / Minecraft 1.20.1 (`D:\BDC\Minecraft\`), et
  `Mods tiers et modpacks/` pour les pièges de mods présents ici (Create Crafts & Additions, Lootr,
  Sophisticated Storage…). La consulter avant de diagnostiquer.
