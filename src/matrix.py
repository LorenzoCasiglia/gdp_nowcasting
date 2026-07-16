# matrices initialization for dynamic factor model

import numpy as np
import pandas as pd


PARAM_NAMES = [
    "gamma_gdp",
    "gamma_1",
    "gamma_2",
    "gamma_3",
    "gamma_4",
    "gamma_5",
    "gamma_6",
    "varphi_1",
    "varphi_2",
    "psi_gdp1",
    "psi_gdp2",
    "psi_11",
    "psi_12",
    "psi_21",
    "psi_22",
    "psi_31",
    "psi_32",
    "psi_41",
    "psi_42",
    "psi_51",
    "psi_52",
    "psi_61",
    "psi_62",
    "sigma2_gdp",
    "sigma2_1",
    "sigma2_2",
    "sigma2_3",
    "sigma2_4",
    "sigma2_5",
    "sigma2_6"
]


def matrices(param_list):

    assert len(param_list) == len(PARAM_NAMES), (f"expected {len(PARAM_NAMES)} parameters, got {len(param_list)}")

    params = dict(zip(PARAM_NAMES, param_list))

    # Matrix F

    F = np.zeros(shape=(20,20))

    F[0,:2] = [params['varphi_1'], params['varphi_2']]

    F[1:3,0:2] = np.eye(2)

    F[3,3:5] = [params['psi_gdp1'] , params['psi_gdp2']]

    F[4,3] = 1

    F[5,2] = params['gamma_gdp']

    F[5,4] = 1

    F[6:8,5:7] = np.eye(2)

    F[8,8:10] = [params['psi_11'], params['psi_12']]

    F[9,8] = 1

    F[10,10:12] = [params['psi_21'], params['psi_22']]

    F[11,10] = 1

    F[12,12:14] = [params['psi_31'], params['psi_32']]

    F[13,12] = 1

    F[14,14:16] = [params['psi_41'], params['psi_42']]

    F[15,14] = 1

    F[16,16:18] = [params['psi_51'], params['psi_52']]

    F[17,16] = 1

    F[18,18:] = [params['psi_61'], params['psi_62']]

    F[19,18] = 1

    
    # Matrix Q

    Q = np.diag([1,
                 0,
                 0,
                 params['sigma2_gdp']**2,
                 0,
                 0,
                 0,
                 0,
                 params['sigma2_1']**2,
                 0,
                 params['sigma2_2']**2,
                 0,
                 params['sigma2_3']**2,
                 0,
                 params['sigma2_4']**2,
                 0,
                 params['sigma2_5']**2,
                 0,
                 params['sigma2_6']**2,
                 0])
    

    # Matrix H

    H = np.zeros(shape=(20,7))

    H[1,0] = (1/3) * params['gamma_gdp']

    H[2,0] = (2/3) * params['gamma_gdp']

    H[3,0] = 1/3

    H[4,0] = 2/3

    H[5:8,0] = [1 , 2/3 , 1/3]

    H[1,1] = params['gamma_1']

    H[8,1] = 1

    H[1,2] = params['gamma_2']

    H[10,2] = 1

    H[1,3] = params['gamma_3']

    H[12,3] = 1

    H[1,4] = params['gamma_4']

    H[14,4] = 1

    H[0,5] = params['gamma_5']

    H[16,5] = 1

    H[1,6] = params['gamma_6']

    H[18,6] = 1

    return F, Q, H, params
