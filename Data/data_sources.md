## DATA SOURCES

All series are pulled from ISTAT's SDMX REST API (see `src/download_series.py`,
`istat_sdmx` dict). Each entry below lists the `agency,dataflow,version` triple
and the `key` used to build the request:

```
https://esploradati.istat.it/SDMXWS/rest/data/{agency},{dataflow},{version}/{key}
```

Each run saves one CSV per series (native ISTAT columns, untouched) plus a
`metadata.json` under `Data/vintages/<run_date>/`, so a given day's pull can
always be reproduced.

### Target variable

#### GDP

Lato produzione, valore PIL a prezzi concatenati (anno base 2020), dati
destagionalizzati. Quarterly.

- `agency,dataflow,version`: `IT1,163_184_DF_DCCN_PILQ_1,1.0`
- `key`: `Q.IT.B1GQ_B_W2_S1.L_2020.Y.`
- unit: EUR, millions (`UNIT_MULT=6`)

### Hard indicators

#### IPI

Indice della produzione industriale, dati destagionalizzati, anno base 2021.
Monthly.

- `agency,dataflow,version`: `IT1,115_333_DF_DCSC_INDXPRODIND_1_6,1.0`
- `key`: `M.IT.IND_PROD_21.Y.0020`

#### Retail

Valore delle vendite al dettaglio (indice del fatturato), destagionalizzato,
anno base 2021, totale settori/classi dimensionali. Monthly.

- `agency,dataflow,version`: `IT1,120_337_DF_DCSC_COMMDET_1_12,1.0`
- `key`: `M.IT.RTD_TURN_VAL_21.Y.99..TOTAL`

#### Employment

Occupati destagionalizzati, totale, classe di età 15-64 anni. Monthly.

- `agency,dataflow,version`: `IT1,150_875_DF_DCCV_OCCUPATIMENS1_2,1.0`
- `key`: `M.IT.EMP.Y.9.Y15-64...2026M7G2`
- unit: thousands of persons

#### Income

Indice delle retribuzioni orarie contrattuali, anno base 2021. Monthly.

- `agency,dataflow,version`: `IT1,535_194_DF_DCSC_GI_RE_10,1.0`
- `key`: `M.IT.WAGE_H_GI_21.Y.10.0015`

### Soft indicators

#### NIC_XNRG_FOOD

Indice nazionale dei prezzi al consumo (NIC), componente core (esclusi
energia e alimentari). Monthly.

- `agency,dataflow,version`: `IT1,167_745_DF_DCSP_NIC1B2025_6,1.0`
- `key`: `M.IT.39.6.TOTXNRG_FOOD`

#### Production expectations

Inchiesta imprese manifatturiere, aspettative di produzione (saldi),
destagionalizzato, anno base 2021, totale classi dimensionali. Monthly.

- `agency,dataflow,version`: `IT1,111_263_DF_DCSC_FIDIMPRMAN_17,1.0`
- `key`: `M.IT.TENPRO_S_21.Y.C.`

