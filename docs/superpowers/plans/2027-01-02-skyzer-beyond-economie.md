# Économie de `skyzer_beyond` — plan

> Exécution directe dans la session (pas de sous-agents). Spec : `docs/superpowers/specs/2027-01-02-skyzer-beyond-config-design.md`, §3.

**But :** environ 150 articles au Comptoir, vente plafonnée à 100 Éclats par jour, aucune étape de quête en vente.

## Fichiers
- `.pourclaude/economie/catalogue.py` : la table des articles (source), le contrôle et l'écriture.
- `config/skyzer_beyond/shop/categories.json`, `shop/articles/<catégorie>.json` : générés.
- `defaultconfigs/skyzer_beyond-server.toml` : `[shop] dailySellLimit = 64`.
- `contracts/`, `daily_rewards.json` : inchangés.

## Contrôles (le script refuse d'écrire si l'un échoue)
1. Chaque objet existe dans le dump ; ids d'article uniques ; catégorie connue.
2. Prix dans la fourchette du palier (Éclats) : 0 : 0,5–10 ; 1 : 5–30 ; 2 : 20–120 ; 3 : 80–400 ; 4 : 300–1000.
3. Palier ≥ 1 : `dailyLimit` obligatoire.
4. Au plus 15 articles rachetés ; somme `sellPrice × dailySellLimit` ≤ 100 Éclats ; rachat ≤ 40 % de l'achat.
5. Aucun objet de la liste `JALONS` (étapes de quête) n'est en vente.

## Tâches
- [ ] Écrire le script et le lancer en contrôle seul (`python -I catalogue.py --check`).
- [ ] Générer le Comptoir et les réglages serveur.
- [ ] Relire les fichiers (JSON valides, comptes), commiter les seuls fichiers touchés, pousser.

## À vérifier en jeu (Killian)
`/skz shop reload` sans erreur dans le journal ; un article de chaque catégorie affiché avec son nom ; vente
d'un article au-delà de sa limite refusée.
