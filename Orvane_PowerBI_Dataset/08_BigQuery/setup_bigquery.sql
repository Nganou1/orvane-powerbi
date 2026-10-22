-- =====================================================================
-- Groupe Orvane — mise en place BigQuery (données fictives)
-- Remplacer VOTRE_PROJET par l'identifiant de votre projet GCP.
-- =====================================================================

-- 1) Jeu de données (région UE, cohérente avec un groupe français)
CREATE SCHEMA IF NOT EXISTS `VOTRE_PROJET.orvane_ecommerce`
OPTIONS (location = 'EU', description = 'Groupe Orvane - transactions e-commerce (fictif)');

-- 2) Table partitionnée par jour et clusterisée (réduit les coûts de requête en DirectQuery)
CREATE TABLE IF NOT EXISTS `VOTRE_PROJET.orvane_ecommerce.transactions`
(
  transaction_id STRING NOT NULL,
  horodatage     DATETIME NOT NULL,
  code_filiale   STRING,
  code_pays      STRING,
  code_produit   STRING,
  quantite       INT64,
  montant_eur    NUMERIC,
  client_id      STRING,
  appareil       STRING,
  source_trafic  STRING,
  statut         STRING
)
PARTITION BY DATE(horodatage)
CLUSTER BY code_filiale, code_pays;

-- 3) Chargement du fichier transactions_ecommerce.csv.gz
--    Option A (console) : Table > Ajouter des données > Importer un fichier local, format CSV,
--                         1 ligne d'en-tête à ignorer, schéma : utiliser la table existante.
--    Option B (Cloud Shell, après avoir importé le fichier dans l'environnement) :
--    bq load --source_format=CSV --skip_leading_rows=1 \
--      VOTRE_PROJET:orvane_ecommerce.transactions ./transactions_ecommerce.csv.gz

-- 4) Contrôle
SELECT code_filiale, COUNT(*) AS nb_transactions, ROUND(SUM(montant_eur), 0) AS ca_eur
FROM `VOTRE_PROJET.orvane_ecommerce.transactions`
WHERE statut = 'Livrée'
GROUP BY code_filiale
ORDER BY ca_eur DESC;

-- 5) Vue agrégée journalière : utile pour le mode Double et la table d'agrégation
CREATE OR REPLACE VIEW `VOTRE_PROJET.orvane_ecommerce.v_ventes_jour` AS
SELECT DATE(horodatage) AS date_jour, code_filiale, code_pays, appareil, source_trafic,
       COUNT(*) AS nb_transactions,
       COUNT(DISTINCT client_id) AS nb_clients,
       SUM(IF(statut = 'Livrée', montant_eur, 0)) AS ca_livre_eur,
       SUM(IF(statut <> 'Livrée', montant_eur, 0)) AS montant_annule_rembourse_eur
FROM `VOTRE_PROJET.orvane_ecommerce.transactions`
GROUP BY 1, 2, 3, 4, 5;
