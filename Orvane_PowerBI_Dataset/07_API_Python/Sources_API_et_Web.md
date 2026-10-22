# Sources en ligne du projet Groupe Orvane

Ces sources sont **réelles et publiques**. Tout le reste du jeu de données est **fictif**.

## 1. API REST — taux de change BCE (Frankfurter)
- Sans clé d'API. Données de référence publiées par la Banque centrale européenne.
- Série temporelle nécessaire au projet (1 EUR = x devise) :
  `https://api.frankfurter.dev/v1/2022-01-01..2026-08-31?symbols=USD,GBP,CHF,PLN,CAD,MXN,BRL,CNY,JPY,SGD,INR,AUD`
- Réponse JSON : `{ "base": "EUR", "start_date": ..., "end_date": ..., "rates": { "2022-01-03": { "USD": ..., ... }, ... } }`
- Usage : convertir `Montant_Devise` des ventes en euros au taux réel, puis comparer au taux budget (`Taux_Budget`) → **effet de change**.
- Documentation : https://frankfurter.dev

## 2. API REST — jours fériés en France (api.gouv.fr)
- `https://calendrier.api.gouv.fr/jours-feries/metropole.json`
- Réponse : un objet JSON `{ "2026-01-01": "1er janvier", ... }` (clés = dates).
- Usage : colonne « Jour ouvré » dans la table Calendrier (délais de résolution des tickets en jours ouvrés).

## 3. Page web — tableau de composition du CAC 40
- `https://fr.wikipedia.org/wiki/CAC_40` (connecteur **Web**, onglet *Affichage Web* / tables suggérées).
- Usage : contrôler que `CAC40_Societes_Benchmark.csv` est à jour (anti-jointure).
- Le fichier du projet reprend la composition connue au 20/03/2026 (entrée d'Eiffage et sortie d'Edenred le 22/12/2025). Les révisions trimestrielles suivantes (juin et septembre 2026) peuvent l'avoir modifiée : la page web ou euronext.com fait foi.

## 4. Script Python — cours de bourse (yfinance)
- `cours_cac40.py`, à coller dans *Obtenir des données > Script Python*.
- Attention : une source Python nécessite une **passerelle en mode personnel** pour être actualisée dans Power BI Service.
