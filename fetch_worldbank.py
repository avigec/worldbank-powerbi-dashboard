import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

CODES = [
    "NY.GDP.MKTP.KD.ZG", "NY.GDP.PCAP.CD", "FP.CPI.TOTL.ZG",
    "SL.UEM.TOTL.ZS", "SL.UEM.1524.ZS", "SL.TLF.TOTL.IN",
    "NE.EXP.GNFS.CD", "NE.IMP.GNFS.CD",
    "SI.POV.NAHC", "SI.POV.GINI",
    "EG.FEC.RNEW.ZS", "AG.LND.FRST.ZS", "AG.LND.TOTL.K2", "AG.SRF.TOTL.K2",
    "SP.DYN.LE00.IN", "SP.DYN.IMRT.IN", "SH.H2O.BASW.ZS", "SH.XPD.CHEX.GD.ZS",
    "SH.IMM.IDPT", "SH.IMM.MEAS", "SH.STA.MMRT", "SH.DTH.COMM.ZS",
    "SH.TBS.INCD", "SH.STA.BRTC.ZS", "SP.POP.65UP.TO.ZS", "SH.HIV.INCD.ZS",
    "IT.NET.USER.ZS", "IT.CEL.SETS.P2",
]

session = requests.Session()
retry = Retry(total=5, backoff_factor=2, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retry))


def get_all(url, **params):
    params.update(format="json", per_page=20000, page=1)
    rows = []
    while True:
        r = session.get(url, params=params, timeout=60)
        r.raise_for_status()
        data = r.json()
        if len(data) < 2 or not data[1]:
            raise ValueError(f"No data returned: {r.url} {data[0]}")
        rows += data[1]
        if params["page"] >= data[0]["pages"]:
            return rows
        params["page"] += 1


countries = pd.DataFrame([
    {"country_id": c["iso2Code"], "region": c["region"]["value"].strip(),
     "incomeLevel": c["incomeLevel"]["value"], "lendingType": c["lendingType"]["value"],
     "longitude": c["longitude"], "latitude": c["latitude"]}
    for c in get_all("https://api.worldbank.org/v2/country")
])
countries = countries[countries["region"] != "Aggregates"]

records = []
for code in CODES:
    url = f"https://api.worldbank.org/v2/country/all/indicator/{code}"
    for x in get_all(url, date="2016:2026"):
        records.append({
            "country_id": x["country"]["id"], "country_value": x["country"]["value"],
            "indicator_name": x["indicator"]["value"],
            "year": int(x["date"]), "value": x["value"],
        })

api_data = pd.DataFrame(records).merge(countries, on="country_id")
for col in ["value", "longitude", "latitude"]:
    api_data[col] = pd.to_numeric(api_data[col], errors="coerce")
