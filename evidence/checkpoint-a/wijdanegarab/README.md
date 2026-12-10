# Checkpoint A — wijdanegarab

## Étudiante

- Nom : Wijdane Garab
- GitHub : @wijdanegarab

## Contribution

- Branche : `feature/analytics`
- Commit principal : `de81a5c` (refactor: reuse market summary display)
- Fusion dans le `main` local par fast-forward

## Travail réalisé

J'ai lancé MarketPulse dans le Codespace. J'ai vérifié l'état du dépôt avec Git, puis j'ai fusionné `feature/analytics` dans `main`.

## Preuves

Les captures ont été prises le 25 novembre 2026 dans mon Codespace, pendant les TD01 à TD04.

- `01_terminal_python.png` : exécution de `python src/main.py`. On voit le résumé AAPL / S&P 500, la période d'un mois, l'intervalle Daily et 21 observations.
- `02_git_status_log.png` : `git status` et `git log --oneline -10` sur `main`.
- `03_branch_merge.png` : `git branch`, `git branch --merged` et `git log --oneline --graph --decorate --all`. La fusion est un fast-forward, donc le graphe est linéaire. `git branch --merged` montre bien que `feature/analytics` est intégrée à `main`.
