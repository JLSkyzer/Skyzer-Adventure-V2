# Économie de `skyzer_beyond` — plan

> Exécution directe dans la session (pas de sous-agents). Spec : `docs/superpowers/specs/2027-01-02-skyzer-beyond-config-design.md`, §3.

**But :** environ 150 articles au Comptoir, aucune limite d’achat ni de vente, aucune étape de quête en vente.

## Fichiers
- `.pourclaude/economie/catalogue.py` : la table des articles (source), le contrôle et l'écriture.
- `config/skyzer_beyond/shop/categories.json`, `shop/articles/<catégorie>.json` : générés.
- `defaultconfigs/skyzer_beyond-server.toml` : `[shop] dailySellLimit = 0`, `[market] floorPercent = 0`.
- `contracts/`, `daily_rewards.json` : inchangés.

## Contrôles
1. Chaque objet existe ; ids uniques. 2. Prix dans la fourchette du palier.
3. Au plus 15 articles rachetés ; rachat ≤ 40 % de l'achat. 4. Aucune étape de quête en vente.

Depuis le 2027-01-02 : aucune limite d'achat ni de vente (spec §3.3).

## Tâches
- [ ] Écrire le script et le lancer en contrôle seul (`python -I catalogue.py --check`).
- [ ] Générer le Comptoir et les réglages serveur.
- [ ] Relire les fichiers (JSON valides, comptes), commiter les seuls fichiers touchés, pousser.

## À vérifier en jeu (Killian)
`/skz shop reload` sans erreur dans le journal ; un article de chaque catégorie affiché avec son nom ; vente
d'une grande quantité : le prix de rachat baisse.
