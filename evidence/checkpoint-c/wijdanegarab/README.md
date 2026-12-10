# Checkpoint C — wijdanegarab

Statut : **COMPLETE** (mode Bloomberg `APPROVED_SAMPLE`, autorisé).

Validation le 10 décembre 2026 dans mon Codespace, sur un clone neuf de `main` au commit `9243f4b`, avec un environnement virtuel neuf et Python 3.14.2.

| Fichier | Contenu |
| --- | --- |
| `01_final_market_data.png` | CLI `python src/main.py` en mode `APPROVED_SAMPLE` : AAPL +6.48 %, SP500 +2.15 %, performance relative +4.33 pts, 21 dates communes (2026-09-01 au 2026-09-30, Daily). |
| `02_dash_dashboard.png` | Dashboard lancé avec `python src/dashboard.py` (port 8050 privé du Codespace) : en-tête, trois KPI, carte de période et graphique en base 100. |
| `03_final_pull_request.png` | Ma PR #6 du TD09 (`feature/bloomberg-field-mapping` vers `main`). Elle ajoute `docs/BLOOMBERG_FIELD_MAPPING.md` : les modes APPROVED_SAMPLE et LIVE, les identifiants Bloomberg et la correspondance des 7 champs canoniques. Allan Haillant l'a approuvée avant la fusion (commit `dc20f89`). |
| `04_reproducible_run.png` | Clone neuf, `venv`, `pip install -r requirements.txt`, 5 tests `unittest`, validations analytics et Bloomberg, puis exécution du CLI. |

## Interactions testées sur le dashboard

- Thème : clair, sombre, clair, sombre. Le bouton garde son compteur.
- Case Benchmark : décochée, la courbe SP500 disparaît ; cochée, elle revient.
- Les KPI et la période restent identiques dans les quatre situations.

## Mode Bloomberg

Le hook `LIVE` lève `NotImplementedError` (vérifié par `tests.test_bloomberg_provider`). L'accès au Terminal via Splashtop ne rend pas `blpapi` disponible dans Codespaces. Les données viennent donc du fichier pédagogique autorisé `data/sample/bloomberg_reference_sample.json`.

## Limite observée

En thème sombre, le libellé « Benchmark » de la case à cocher est peu lisible : il reste en couleur foncée sur fond sombre.
