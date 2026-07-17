# Script to download ISTAT data and store each dataset in a dictionary

import json
import time
from datetime import date, datetime
from io import StringIO
from pathlib import Path

import pandas as pd
import requests

# Downloading

istat_sdmx = {
    "GDP": {
        "agency": "IT1",
        "dataflow": "163_184_DF_DCCN_PILQ_1",
        "version": "1.0",
        "key": "Q.IT.B1GQ_B_W2_S1.L_2020.Y.2026M5",
    },
    "IPI": {
        "agency": "IT1",
        "dataflow": "115_333_DF_DCSC_INDXPRODIND_1_6",
        "version": "1.0",
        "key": "M.IT.IND_PROD_21.Y.0020",
    },
    "Retail": {
        "agency": "IT1",
        "dataflow": "120_337_DF_DCSC_COMMDET_1_12",
        "version": "1.0",
        "key": "M.IT.RTD_TURN_VAL_21.Y.99..TOTAL",
    },
    "Employment": {
        "agency": "IT1",
        "dataflow": "150_875_DF_DCCV_OCCUPATIMENS1_2",
        "version": "1.0",
        "key": "M.IT.EMP.Y.9.Y15-64...2026M7G2",
    },
    "Income": {
        "agency": "IT1",
        "dataflow": "535_194_DF_DCSC_GI_RE_10",
        "version": "1.0",
        "key": "M.IT.WAGE_H_GI_21.Y.10.0015",
    },
    "NIC": {
        "agency": "IT1",
        "dataflow": "167_745_DF_DCSP_NIC1B2025_6",
        "version": "1.0",
        "key": "M.IT.39.6.TOTXNRG_FOOD",
    },
    "Prod_Exp": {
        "agency": "IT1",
        "dataflow": "111_263_DF_DCSC_FIDIMPRMAN_17",
        "version": "1.0",
        "key": "M.IT.TENPRO_S_21.Y.C.",
    }
}


base_url = "https://esploradati.istat.it/SDMXWS/rest/data/"

datasets = {}

for name, info in istat_sdmx.items():

    print(f"Downloading {name}...")

    agency = info["agency"]
    dataflow = info["dataflow"]
    version = info["version"]
    key = info["key"]

    url = f"{base_url}{agency},{dataflow},{version}/{key}"

    try:
        response = requests.get(
            url,
            headers={"Accept": "text/csv"},
            timeout=60,
        )

        response.raise_for_status()

        df = pd.read_csv(StringIO(response.text))

        datasets[name] = df

        print(f"OK {name}: {len(df)} observations downloaded")

    except requests.exceptions.RequestException as e:
        print(f" Failed to download {name}: {e}")

    time.sleep(1)


print("\nDownload completed.")
print(f"Successfully downloaded {len(datasets)} datasets.")

# Saving

run_date = date.today().isoformat()
vintage_dir = Path("Data") / "vintages" / run_date
vintage_dir.mkdir(parents=True, exist_ok=True)

metadata = {
    "run_date": run_date,
    "run_timestamp": datetime.now().isoformat(timespec="seconds"),
    "series": {},
}

for name, df in datasets.items():
    csv_path = vintage_dir / f"{name}.csv"
    df.to_csv(csv_path, index=False)

    last_observation = None
    if "TIME_PERIOD" in df.columns and len(df) > 0:
        last_observation = str(df["TIME_PERIOD"].max())

    info = istat_sdmx[name]
    metadata["series"][name] = {
        "agency": info["agency"],
        "dataflow": info["dataflow"],
        "version": info["version"],
        "key": info["key"],
        "n_obs": len(df),
        "last_observation": last_observation,
        "csv_file": csv_path.name,
    }

with open(vintage_dir / "metadata.json", "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=2, ensure_ascii=False)

print(f"Saved {len(datasets)} series and metadata.json to {vintage_dir}")


# Final dataframe

varlist = ['GDP.csv','Employment.csv','Income.csv','IPI.csv','NIC.csv','Prod_Exp.csv','Retail.csv']

series_list = []

for var in varlist:
    serie = pd.read_csv(vintage_dir / var, index_col='TIME_PERIOD').loc[:, 'OBS_VALUE']
    serie.index = serie.index.map(pd.Period).map(lambda p: p.to_timestamp(how='end').normalize())
    series_list.append(serie)

df = pd.concat(series_list, axis=1, join='outer',sort=True)
df.columns = [v.replace('.csv', '') for v in varlist]

df.to_csv(vintage_dir / 'final.csv', index=True)

print('Created final dataset: final.csv')