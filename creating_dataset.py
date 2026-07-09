# scrpit to download ISTAT data and create the dataset

import numpy as np
import requests
import pandas as pd
from io import StringIO
import time
from pathlib import Path


istat_sdmx = {
    'GDP':{
        'dataflow':'163_184_DF_DCCN_PILQ_1',
        'key':'Q.IT.B1GQ_B_W2_S1+D1_D_W2_S1.L_2020+V.Y'
    },
    'IPI':{
        'dataflow':'115_333_DF_DCSC_INDXPRODIND_1_6',
        'key':'M.IT.IND_PROD_21.Y.0020'
    },
    'Retail':{
        'dataflow':'120_337_DF_DCSC_COMMDET_1_15',
        'key':'M..RTD_TURN_VOL_21.Y.99.9.'
    },
    'Employement':{
        'dataflow':'150_875_DF_DCCV_OCCUPATIMENS1_2',
        'key':'M.IT.EMP.Y.9.Y15-64...2026M7G2'
    },
    'Income':{
        'dataflow':'535_194_DF_DCSC_GI_RE_10',
        'key':'M.IT.WAGE_H_GI_21.Y.10.0015'
    },
    'IPCA mom':{
        'dataflow':'168_761_DF_DCSP_IPCA1B2025_1',
        'key':'M.IT.87.6.TOTXNRG'
    },
    'Producers conf':{
        'dataflow':'6_64_DF_DCSC_IESI_2',
        'key':'M.IT.IESI_21.Y.C-F-45-47-0017'
    },
    'Consumer conf':{
        'dataflow':'30_264_DF_DCSC_FIDCONS_1',
        'key':'M.IT.COF_PER_21_WE.N....'
    }
    }


df_list =[]

for i in istat_sdmx.keys:

    dataflow = istat_sdmx[i]['dataflow']

    key = istat_sdmx[i]['key']

    base_url = ("https://esploradati.istat.it/" "SDMXWS/rest/data/")

    url = base_url + dataflow + key

    response = requests.get(url,headers={"Accept":"text/csv"})

    if response.status_code != 200:
        raise Exception(f"Error API: {response.status_code}")

    df = pd.read_csv(StringIO(response.text))

    df_list.append(df)

    time.sleep(20)

final_df = np.concatenate(df_list,axis=1)

final_df.to_csv(,index=True)

