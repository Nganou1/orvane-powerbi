# Groupe Orvane — Jeu de données du projet Power BI

> **Cas d'étude fictif.** Le Groupe Orvane, ses 11 filiales, ses collaborateurs et tous les chiffres internes sont inventés.
> Seules les sources en ligne du dossier `07_API_Python` (taux BCE, jours fériés, composition et cours du CAC 40) sont réelles.
> À afficher dans le rapport publié : « Données simulées — cas d'étude fictif ».

## Le contexte

Le **Groupe Orvane** est un conglomérat français fictif : environ 18,4 Md€ de chiffre d'affaires en 2025 et environ 45 000 salariés.
Il est organisé en **11 filiales**, une par secteur du CAC 40, plus le **siège et la DSI groupe** (code `G00`).
Chaque filiale est comparée à ses **pairs réels du CAC 40** (cours de bourse).

Vous êtes dans la **cellule Data & BI de la DSI** (500 collaborateurs). Votre mission est de livrer le rapport de pilotage groupe :
une vue consolidée, une page par filiale, des pages transverses (marché, RH, DSI) et la diffusion sécurisée dans Power BI Service.

**Historique couvert :** janvier 2022 → août 2026 (56 mois). Le mois de septembre 2026 n'est pas clôturé.

| Code | Filiale | Secteur |
|---|---|---|
| F01 | Orvane Aerospace & Industries | Industrie, Aéronautique & Ingénierie |
| F02 | Orvane Maison de Luxe | Luxe, Cosmétiques & Biens de consommation |
| F03 | Orvane Finance & Assurance | Services Financiers & Assurance |
| F04 | Orvane Santé | Santé & Pharmacie |
| F05 | Orvane Énergies | Énergie & Services aux collectivités |
| F06 | Orvane Matériaux & Chimie | Matériaux de base & Chimie |
| F07 | Orvane Distribution | Consommation courante & Grande distribution |
| F08 | Orvane Digital | Technologies de l'information |
| F09 | Orvane Construction & Concessions | BTP, Construction & Concessions |
| F10 | Orvane Mobilité | Automobile & Équipementiers |
| F11 | Orvane Services, Télécoms & Immobilier | Services, Télécoms & Immobilier |
| G00 | Orvane Siège & DSI Groupe | Fonctions Groupe |

## Arborescence

```
01_Referentiel/   Referentiel_Groupe.xlsx · Pays.csv · CAC40_Societes_Benchmark.csv
02_Ventes/        Ventes_2022.csv … Ventes_2026.csv        → connecteur Dossier
03_Finance/       Finance_Filiales.xlsx                     → réel + budget, format large
04_RH/            RH_Effectifs.json · DSI_Collaborateurs.csv
05_Operations/    KPI_Metiers.csv · KPI_Referentiel.csv · Stocks_Entrepots.csv
06_DSI/           Tickets_DSI.csv · Projets_DSI.pdf · Budget_IT_DSI.xlsx (→ à déposer sur SharePoint)
07_API_Python/    cours_cac40.py · Sources_API_et_Web.md
08_BigQuery/      transactions_ecommerce.csv.gz · setup_bigquery.sql
09_Securite/      Securite_RLS.csv
```

## Dictionnaire des données

### 01_Referentiel

**Referentiel_Groupe.xlsx**, feuille `Filiales` (12 lignes, en-têtes en **ligne 4**, un titre au-dessus)

| Colonne | Description |
|---|---|
| CodeFiliale | Clé : F01 à F11, G00 |
| NomFiliale, Secteur, DirigeantFiliale | Libellés |
| DateCreation | Date de création |
| SiegeVille, SiegeCodePays | Siège social |
| EffectifCible2026 | Objectif d'effectif |
| ObjectifMargeEBITDA | Objectif de marge (fraction ; vide pour G00) |

**Referentiel_Groupe.xlsx**, feuille `Produits` (66 lignes, 6 gammes par filiale)

| Colonne | Description |
|---|---|
| CodeProduit | Clé, format `F02-MAR-001` : filiale, famille, numéro |
| LibelleProduit | Libellé |
| Attributs | **Texte JSON** : `categorie`, `sous_categorie`, `cycle_vie`, `tags` (liste) |
| PrixUnitaireEUR | Prix catalogue |
| TauxCoutStandard | Coût standard en fraction du prix |

**Referentiel_Groupe.xlsx**, feuille `Entrepots` (24 lignes) : `CodeEntrepot`, `NomEntrepot`, `CodeFiliale`.

**Pays.csv** (18 lignes) : `CodePays` (ISO2), `Pays`, `Region`, `Continent`, `Devise`, `Latitude`, `Longitude`, `Capitale`.

**CAC40_Societes_Benchmark.csv** (40 lignes) : `Societe`, `TickerYahoo`, `CodeFilialeBenchmark`, `SecteurProjet`.

### 02_Ventes — Ventes_AAAA.csv (≈ 82 000 lignes au total, séparateur `,`, UTF-8)

Grain : **mois × filiale × pays × produit × canal**.

| Colonne | Description |
|---|---|
| IdLigne | Identifiant de ligne |
| Date | 1er jour du mois |
| CodeFiliale, CodePays, CodeProduit | Clés étrangères |
| Canal | Direct / Distributeurs / E-commerce |
| TypeLigne | Vente / Retour (les retours ont des montants négatifs) |
| Quantite | Quantité |
| Devise | Devise de facturation, celle du pays |
| Montant_Devise | CA brut en **devise locale** |
| Remise_Devise | Remise accordée, en devise locale |
| Cout_Devise | Coût des ventes, en devise locale |

Montants convertis au **taux budget** de l'année (feuille `Taux_Budget`). Pour les avoir en euros, il faut diviser par le taux.

### 03_Finance — Finance_Filiales.xlsx (k€)

- Feuilles `Reel_2022` à `Reel_2026`, puis `Budget_2025` et `Budget_2026`.
- Chaque feuille a un titre en lignes 1-2 et les en-têtes en ligne 4 : `CodeFiliale`, `Filiale`, `Poste`, `Janv` … `Déc`, `Total` (formule).
- Postes : Chiffre d'affaires, Achats consommés, Charges de personnel, Autres charges externes, Dotations aux amortissements, Résultat financier, Impôt sur les sociétés.
- Convention de signe : produits positifs, charges négatives.
- EBITDA = CA + Achats + Personnel + Autres charges externes.
- `Reel_2026` s'arrête à août : les colonnes Sept-Déc sont vides.
- Feuille `Taux_Budget` : `Annee`, `Devise`, `Taux_1EUR`.

### 04_RH

**RH_Effectifs.json** : JSON imbriqué. On descend dans `filiales[]`, puis `historique[]` (un élément par mois), qui contient :
- `mois` ;
- `effectifs` : `cdi`, `cdd`, `interim_etp` ;
- `mouvements` : `entrees`, `sorties` ;
- `absenteisme_jours`.

Les effectifs sont des **photos de fin de mois** : c'est une mesure semi-additive.

**DSI_Collaborateurs.csv** (séparateur `;`, 625 lignes, dont **500 actifs**)

| Colonne | Description |
|---|---|
| Matricule | Clé |
| NomComplet | Format `NOM Prénom` |
| Email | Adresse e-mail |
| Pole, Poste, Niveau, Site | Organisation |
| MatriculeManager | Hiérarchie (auto-référence) |
| DateEntree, DateSortie | DateSortie vide = actif |
| Contrat | Type de contrat |
| SalaireBrutAnnuel | Salaire |
| JoursTeletravail | Jours de télétravail |
| Competences | Liste JSON |

### 05_Operations

**KPI_Referentiel.csv** (33 KPI métier, 3 par filiale) : `CodeKPI`, `CodeFiliale`, `LibelleKPI`, `Unite`, `Agregation`, `SensFavorable`.
- `Agregation` vaut **Somme**, **Moyenne** ou **Dernière valeur**.
- `SensFavorable` vaut Hausse ou Baisse.

**KPI_Metiers.csv** (format long) : `DateMois`, `CodeFiliale`, `CodeKPI`, `Valeur`. Les pourcentages sont stockés en fraction.

**Stocks_Entrepots.csv** : `DateArrete` (fin de mois), `CodeEntrepot`, `ValeurStock_kEUR`, `NbReferencesStock`, `CouvertureJours`. C'est une photo : mesure semi-additive.

### 06_DSI

**Tickets_DSI.csv** (séparateur `;`, 62 000 lignes)

| Colonne | Description |
|---|---|
| NumeroTicket | Clé |
| DateHeureOuverture | Horodatage d'ouverture |
| DateHeureResolution | Horodatage de résolution ; `NULL` si ouvert |
| Priorite | P1 à P4 |
| Categorie | Catégorie de l'incident |
| CodeFilialeDemandeur | Filiale du demandeur |
| MatriculeTechnicien | Technicien affecté |
| Statut | Statut du ticket |
| Satisfaction | Note de 1 à 5, souvent vide |
| CanalOuverture | Canal d'ouverture |

Engagements de résolution (SLA) : P1 = 4 h, P2 = 8 h, P3 = 24 h, P4 = 72 h (heures calendaires).

**Projets_DSI.pdf** : portefeuille de 32 projets réparti sur 2 pages, un tableau par page. Colonnes : code, projet, filiale sponsor, pôle, budget, consommé, avancement, dates, météo.

**Budget_IT_DSI.xlsx** : `Annee`, `Mois`, `Pole`, `Nature` (OPEX/CAPEX), `Budget_kEUR`, `Reel_kEUR` (vide si le mois n'est pas clôturé). **À déposer sur un site SharePoint** de votre tenant d'essai, puis à connecter depuis SharePoint.

### 08_BigQuery — transactions_ecommerce.csv.gz

- 320 000 transactions, de janvier 2024 à août 2026.
- 5 filiales vendent en ligne : F02, F04, F07, F10, F11.
- Colonnes : `transaction_id`, `horodatage`, `code_filiale`, `code_pays`, `code_produit`, `quantite`, `montant_eur`, `client_id`, `appareil`, `source_trafic`, `statut`.
- Chargement : voir `setup_bigquery.sql`.

### 09_Securite — Securite_RLS.csv

- Colonnes : `EmailUtilisateur`, `NomAffiche`, `Role`, `CodeFiliale` (`*` = toutes les filiales).
- **Remplacez `VOTRE-TENANT.onmicrosoft.com`** par les comptes de test que vous créerez dans votre tenant d'essai.
- Le contrôleur de gestion industriel voit **3 filiales** : c'est un cas de RLS dynamique multi-valeurs.

## Couverture de la cheat sheet (sommaire → sources)

| Partie | Notions | Où elles se travaillent |
|---|---|---|
| 1. Power Query | Dossier, combinaison, types, formats régionaux, doublons, erreurs, valeurs manquantes, nettoyage de texte | `02_Ventes` |
| 1. Power Query | Supprimer des lignes d'en-tête, dépivoter, ajouter (empiler) des requêtes, colonne `Total` à écarter | `03_Finance` |
| 1. Power Query | JSON dans une colonne, fractionner une colonne, colonne à partir d'exemples | `Produits`, `DSI_Collaborateurs` |
| 1. Power Query | JSON imbriqué, développement d'enregistrements et de listes | `RH_Effectifs.json` |
| 1. Power Query | Pivoter une colonne | `KPI_Metiers` |
| 1. Power Query | Extraire date et heure, colonne conditionnelle (SLA) | `Tickets_DSI` |
| 1. Power Query | PDF, SharePoint | `Projets_DSI.pdf`, `Budget_IT_DSI.xlsx` |
| 1. Power Query | API, page web, Python, BigQuery, DirectQuery | `07_API_Python`, `08_BigQuery` |
| 1. Power Query | Paramètres, fonctions personnalisées, dossiers de requêtes, désactivation de l'actualisation, dataflows | Toutes les sources |
| 2. Modèle | Étoile, cardinalités, relations inactives | `Tickets_DSI` (2 dates) |
| 2. Modèle | Plusieurs-à-plusieurs, RLS dynamique | `Securite_RLS` |
| 2. Modèle | Intégrité référentielle | `Ventes` → `Produits` |
| 3. Visualisation | Cartes KPI, carte géographique, courbes et prévision, nuage de points et clustering | Tout le modèle |
| 3. Visualisation | Signets, extraction (drill-through), info-bulles, paramètres de champ, Q&R, visuels IA, rapport paginé | Tout le modèle |
| 4. DAX | Time intelligence, calendrier, fonctions de texte, logiques et statistiques | Tout le modèle |
| 4. DAX | Semi-additivité | `RH_Effectifs`, `Stocks` |
| 4. DAX | Groupes de calcul | `KPI` (Somme / Moyenne / Dernière valeur) |
| 4. DAX | PATH | Hiérarchie de la DSI |
| 4. DAX | Performance | `BigQuery`, `Ventes` |
| 5. Service | Espace de travail, application, rôles, abonnements, alertes, tableau de bord, passerelle, actualisation planifiée et incrémentielle, étiquettes de sensibilité, modèle sémantique partagé | Publication finale |

Les anomalies volontaires du jeu de données sont listées dans `ZZ_SPOILER_anomalies_volontaires.md`. Ne l'ouvrez qu'après votre propre profilage.
