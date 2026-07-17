# GDP Nowcasting — Italy

Nowcasting of Italian quarterly GDP growth with a Kalman-filter / dynamic factor model, driven by monthly indicators: industrial production, retail sales, employment, wages, core inflation, and manufacturing production expectations.

## How it works

1. **Download** — `src/download_series.py` pulls each series from ISTAT's SDMX REST API and writes a dated snapshot ("vintage") under `Data/vintages/<run_date>/`: one raw CSV per series, a `metadata.json` with run details, and a combined `final.csv` with all series reindexed to end-of-period timestamps.
2. **Model** — `src/matrix.py` builds the state-space matrices (transition, state covariance, observation) for a dynamic factor model linking the monthly indicators to latent quarterly GDP growth. `src/analysis.py` implements the Kalman filter, maximum-likelihood parameter estimation, and multi-step forecasting.
3. **Analysis** — `Nowcasting_Italian_GDP.ipynb` loads a vintage, transforms/standardizes the series, fits the model, and evaluates one-step-ahead nowcasts against realized GDP.

See `Data/data_sources.md` for the exact ISTAT dataflow/key used for each series.

## Repository structure

```
Data/
  data_sources.md      ISTAT dataflow/key reference for each series
  vintages/<run_date>/ dated snapshots: one raw CSV per series, metadata.json, final.csv
src/
  download_series.py   pulls series from ISTAT's SDMX API, writes a new vintage
  matrix.py            builds the state-space matrices for the dynamic factor model
  analysis.py          Kalman filter, ML parameter estimation, forecasting
Nowcasting_Italian_GDP.ipynb   loads a vintage, fits the model, evaluates nowcasts
requirements.txt       pinned dependencies
```

No test suite or CI is configured yet — this is a research/experimental project, not production code.

## Data source & license

All data is downloaded from [ISTAT](https://www.istat.it) (Istituto Nazionale di Statistica) via its public SDMX API. Per ISTAT's [legal notice](https://www.istat.it/en/legal-notice/), its data and content are released under a **Creative Commons Attribution (CC-BY) license**, which permits copying, redistribution, and adaptation for any purpose, including commercial, provided appropriate credit is given, a link to the license is included, and any changes are indicated.

Source: **ISTAT**, released under CC-BY — https://www.istat.it/en/legal-notice/
