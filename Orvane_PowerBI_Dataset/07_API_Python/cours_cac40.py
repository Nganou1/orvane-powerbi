# -*- coding: utf-8 -*-
"""
Groupe Orvane — Script Python pour Power Query (Obtenir des données > Script Python)
Récupère les cours de clôture mensuels des 40 valeurs du CAC 40 + l'indice (^FCHI)
via la bibliothèque yfinance (API Yahoo Finance, non officielle).

Prérequis (une seule fois, dans l'environnement Python déclaré dans Power BI) :
    pip install pandas matplotlib yfinance

Power BI importe chaque DataFrame défini dans le script : ici `cours` et `anomalies_telechargement`.
Données réelles de marché : ne pas les mélanger avec les données fictives sans le signaler dans le rapport.
"""
import pandas as pd
import yfinance as yf

DATE_DEBUT = "2022-01-01"   # aligné sur l'historique des données du groupe

TICKERS = {
    "^FCHI": "Indice CAC 40",
    "AIR.PA": "Airbus", "SAF.PA": "Safran", "HO.PA": "Thales", "SU.PA": "Schneider Electric", "LR.PA": "Legrand",
    "MC.PA": "LVMH", "RMS.PA": "Hermès", "KER.PA": "Kering", "OR.PA": "L'Oréal", "RI.PA": "Pernod Ricard",
    "CS.PA": "AXA", "BNP.PA": "BNP Paribas", "ACA.PA": "Crédit Agricole", "GLE.PA": "Société Générale", "ENX.PA": "Euronext",
    "SAN.PA": "Sanofi", "EL.PA": "EssilorLuxottica", "ERF.PA": "Eurofins Scientific",
    "TTE.PA": "TotalEnergies", "ENGI.PA": "Engie", "VIE.PA": "Veolia",
    "AI.PA": "Air Liquide", "MT.AS": "ArcelorMittal", "SGO.PA": "Saint-Gobain",
    "CA.PA": "Carrefour", "BN.PA": "Danone",
    "CAP.PA": "Capgemini", "DSY.PA": "Dassault Systèmes", "STMPA.PA": "STMicroelectronics",
    "DG.PA": "Vinci", "EN.PA": "Bouygues", "FGR.PA": "Eiffage",
    "RNO.PA": "Renault", "STLAP.PA": "Stellantis", "ML.PA": "Michelin",
    "ORA.PA": "Orange", "PUB.PA": "Publicis", "AC.PA": "Accor", "URW.PA": "Unibail-Rodamco-Westfield", "BVI.PA": "Bureau Veritas",
}

frames, echecs = [], []
for ticker, societe in TICKERS.items():
    try:
        h = yf.Ticker(ticker).history(start=DATE_DEBUT, interval="1mo", auto_adjust=True)
        if h.empty:
            echecs.append({"TickerYahoo": ticker, "Societe": societe, "Motif": "aucune donnée"})
            continue
        h = h.reset_index()[["Date", "Close", "Volume"]]
        h["Date"] = pd.to_datetime(h["Date"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()
        h["TickerYahoo"], h["Societe"] = ticker, societe
        frames.append(h)
    except Exception as e:  # ticker renommé, réseau, etc.
        echecs.append({"TickerYahoo": ticker, "Societe": societe, "Motif": str(e)[:200]})

cours = pd.concat(frames, ignore_index=True).rename(columns={"Close": "CoursCloture", "Volume": "VolumeEchange"})
cours["CoursCloture"] = cours["CoursCloture"].round(4)
anomalies_telechargement = pd.DataFrame(echecs, columns=["TickerYahoo", "Societe", "Motif"])
