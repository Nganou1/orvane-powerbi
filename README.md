<p align="center"><img src="docs/banner.png" alt="Groupe Orvane · reporting Power BI" width="100%"></p>

<p align="center">
  <img alt="Power BI" src="https://img.shields.io/badge/Power%20BI-0B1A4A?style=flat-square&logo=powerbi&logoColor=white">
  <img alt="DAX" src="https://img.shields.io/badge/DAX-0B1A4A?style=flat-square">
  <img alt="Power Query" src="https://img.shields.io/badge/Power%20Query-0B1A4A?style=flat-square">
  <img alt="PBIP / TMDL" src="https://img.shields.io/badge/PBIP%20/%20TMDL-0B1A4A?style=flat-square">
  <img alt="RLS" src="https://img.shields.io/badge/RLS-0B1A4A?style=flat-square">
  <img alt="Données simulées" src="https://img.shields.io/badge/Donn%C3%A9es%20simul%C3%A9es-0B1A4A?style=flat-square">
</p>

# Groupe Orvane · reporting Power BI d'un groupe multisectoriel

**Franck Nankeng** · Chef de projet SI, Data & IA · [LinkedIn](https://www.linkedin.com/in/franck-nankeng-51b43b297/)

> Cas d'étude fictif : le groupe, ses filiales et les chiffres internes sont simulés.
> Les données de marché (cours et composition du CAC 40, taux de change BCE, jours fériés) sont réelles.

Le Groupe Orvane compte onze filiales, une par secteur du CAC 40, chacune comparée à ses vrais concurrents cotés.
Le rapport couvre toute la chaîne Power BI : sources hétérogènes, nettoyage, modélisation, DAX, visualisation et diffusion sécurisée.

<p align="center"><img src="docs/apercu.gif" alt="Aperçu animé des pages du rapport" width="88%"></p>
<p align="center"><sub>Aperçu animé des pages du rapport (maquettes de conception)</sub></p>


## Ce que contient le rapport

| | |
|---|---|
| **Sources** | Dossier de CSV, Excel au format large, JSON imbriqué, PDF, deux API REST (taux BCE, jours fériés), 320 000 transactions e-commerce compressées ; requêtes BigQuery (DirectQuery), Python et Web prêtes en option |
| **Préparation** | 14 pièges de qualité traités dans Power Query : doublons, libellés incohérents, dates au format français, colonne renommée, colonne de total qui doublait le chiffre d'affaires au dépivotage |
| **Modèle** | 24 tables en étoile, table de dates, 143 mesures DAX (time intelligence, cumul, écart au budget, mesures semi-additives) |
| **Analyse** | Détection d'anomalies qui distingue un vrai incident (arrêt d'usine) d'un pic saisonnier |
| **Sécurité** | Sécurité au niveau des lignes : rôle Direction Groupe et rôle Filiale dynamique (`USERPRINCIPALNAME`), prêts pour Power BI Service |
| **Pages** | Accueil groupe, performance financière, page filiale avec extraction, RH, DSI, e-commerce, contrôles, info-bulle |

### Les pages du rapport

<sub>Maquettes de conception des pages, réalisées avant la construction du rapport.</sub>

| Vue consolidée du groupe | E-commerce |
|---|---|
| ![Vue consolidée du groupe](docs/orvane-accueil.webp) | ![E-commerce](docs/orvane-ecommerce.webp) |
| **Performance financière** | **Filiale Luxe face au CAC 40** |
| ![Performance financière](docs/orvane-finance.webp) | ![Filiale Luxe](docs/orvane-filiale-luxe.webp) |
| **Ressources humaines** | **Pilotage de la DSI** |
| ![RH](docs/orvane-rh.webp) | ![DSI](docs/orvane-dsi.webp) |

## Contenu du dépôt

| Élément | Rôle |
|---|---|
| `Orvane_Pilotage.pbix` | Le rapport, prêt à ouvrir dans Power BI Desktop |
| `Orvane_Pilotage.pbip`, `.Report/`, `.SemanticModel/` | Le même projet au format Power BI Project : modèle en TMDL et rapport en JSON, lisibles et versionnables dans Git |
| `Orvane_PowerBI_Dataset/` | Les données sources, rangées par domaine (ventes, finance, RH, opérations, DSI, sécurité) |
| `docs/` | Maquettes des pages du rapport |

## Ouvrir le rapport

1. Cloner ou télécharger le dépôt.
2. Ouvrir `Orvane_Pilotage.pbix` dans Power BI Desktop.
3. *Transformer les données › Modifier les paramètres* : renseigner dans `pRacine` le chemin du dossier `Orvane_PowerBI_Dataset` sur votre poste, puis *Actualiser*.

Les sources optionnelles (script Python, page web, BigQuery en DirectQuery) ne sont pas chargées par défaut : elles demandent Python avec pandas et yfinance, ou un projet Google Cloud.

---

*English — Fictitious multi-sector group with eleven subsidiaries benchmarked against real CAC 40 peers. Varied sources (CSV folder,
wide Excel, nested JSON, PDF, REST APIs), fourteen data quality traps fixed in Power Query, a 24-table star schema with 143 DAX measures, anomaly detection and
dynamic row-level security. Shipped both as a `.pbix` and as a Git-friendly Power BI Project (TMDL + JSON).*

---

### Autres projets

| [**Horizon_Contrat**](https://github.com/Nganou1/horizon-contrat-excel) | [**Process mining achats**](https://github.com/Nganou1/process-mining-achats) | [**Projets IA & ML**](https://github.com/Nganou1/projets-ia) | [**Estimateur immobilier**](https://github.com/Nganou1/estimateur-immobilier) |
|---|---|---|---|
| Excel expert · Power Pivot · VBA | Python · PM4Py · audit SI | Python · machine learning · deep learning | Python · scikit-learn · Streamlit |

[Tous mes dépôts](https://github.com/Nganou1?tab=repositories) · [LinkedIn](https://www.linkedin.com/in/franck-nankeng-51b43b297/)
