# Checkpoint B — wijdanegarab

## Étudiante

- Nom : Wijdane Garab
- GitHub : @wijdanegarab

## Contribution

- Branches : `feature/td07-analytics-validation`, `feature/td08-yahoo-provider`
- Commits principaux :
  - `4db6638` : feat: add shared analytics and validation script
  - `9c5d40f` : test: clarify analytics validation message and add pandas dependency
  - `1ad0eb6` : feat(provider): add fetch_prices_for_ticker using YAHOO_SYMBOL_MAPPING
- Pull Requests : #4 (TD07) et #5 (TD08)
- Pull Request relue : #1

## Travail réalisé

J'ai écrit `fetch_prices_for_ticker(ticker, period="1mo", interval="1d")` dans le fournisseur Yahoo. La fonction trouve le symbole Yahoo grâce à `YAHOO_SYMBOL_MAPPING` et réutilise `fetch_yahoo_prices()` sans la modifier. Elle lève une `ValueError` pour un ticker inconnu. J'ai aussi ajouté le script de validation du module analytics.

## Principale difficulté

Les cours de l'instrument et du benchmark doivent avoir les mêmes dates avant de calculer quoi que ce soit. Sinon la comparaison n'a pas de sens. C'est le rôle de `align_series()`.

## Preuves

- `01_pull_request.png` : ma PR #5. On voit son titre, l'autrice (wijdanegarab), la branche source `feature/td08-yahoo-provider`, la cible `main`, son statut Merged et l'approbation de dppersoff-bot.
- `02_code_review.png` : mon approbation de la PR #1 de Louis-Alexandre Villard, avant sa fusion. Limite : c'est une approbation sans commentaire écrit.
- `03_yahoo_market_data.png` : récupération en direct depuis Yahoo Finance le 10 décembre 2026 avec `fetch_prices_for_ticker`. On obtient 22 observations pour AAPL et 22 pour SP500 (1 mois, données journalières), du 10 novembre au 10 décembre 2026.
- `04_instrument_benchmark.png` : comparaison d'AAPL et du S&P 500 avec les données Yahoo, sur la même période (1 mois) et le même intervalle (journalier). Il y a 22 dates communes après `align_series()`. On voit le rendement de chaque série et la performance relative. Les valeurs sont celles du moment de l'exécution : le marché était ouvert, donc le dernier cours évolue.
