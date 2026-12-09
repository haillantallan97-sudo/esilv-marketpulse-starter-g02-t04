# Checkpoint C — villardlouisalexandre-dot

Le CLI et Dash utilisent le mode Bloomberg APPROVED_SAMPLE. Le lancement final a été vérifié sur un clone neuf de main au commit 5896d84, avec Python 3.14 et un environnement virtuel neuf.

| Fichier | Contenu |
| --- | --- |
| 01_final_market_data.png | CLI en APPROVED_SAMPLE. |
| 02_dash_dashboard.png | Dashboard exécuté et testé dans Codespaces. |
| 03_final_pull_request.png | Capture GitHub CLI montrant la fusion de la PR #10 et l’approbation enregistrée après la fusion. |
| 04_reproducible_run.png | Tests, CLI et démarrage de Dash depuis un clone neuf de main. |

## Revue de la PR #10

- [Fusion dans main](https://github.com/haillantallan97-sudo/esilv-marketpulse-starter-g02-t04/pull/10#event-38738064455) le 9 décembre 2026 à 11 h 11 (heure de Paris).
- [Approbation d’Allan Haillant](https://github.com/haillantallan97-sudo/esilv-marketpulse-starter-g02-t04/pull/10#pullrequestreview-6258264457) le même jour à 11 h 19 (heure de Paris).

La version de livraison, qui inclut aussi le complément Yahoo du TD08, a été
retestée dans un clone neuf avec Python 3.12. Les tests, le CLI et Dash
fonctionnent, et le test Yahoo a récupéré les cours d’AAPL et du S&P 500.
