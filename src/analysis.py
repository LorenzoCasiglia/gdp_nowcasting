# Kamlan filter

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from src.matrix import matrices, PARAM_NAMES


class analysis:

    def __init__(self, data):
        
        self.data = data
        self.n = data.shape[1]
        self.t = data.shape[0]
        self.param_names = PARAM_NAMES
        self.startval = [0.1] * len(PARAM_NAMES)

        y = pd.DataFrame(data.to_numpy().T)

        rng = np.random.default_rng(seed=8)
        normal = rng.normal(loc=0,scale=1,size= y.shape)
        normal_df = pd.DataFrame(normal,index=y.index,columns=y.columns)
        
        y_normal = y.fillna(normal_df)

        self.marker = y.notna().astype(int).to_numpy()
        self.y_normal = y_normal.to_numpy()
        

        

    def _kalman_filter(self, params):

        marker = self.marker
        y_normal = self.y_normal

        F, Q, H, _ = matrices(params)

        r = F.shape[0]
        n = H.shape[1]
        t = self.t

        states = np.empty(shape=(r,t))
        Ps = np.empty(shape=(r,r,t))
        states_filter = np.empty(shape=(r,t))
        covs = np.empty(shape=(n,t))
        filtered_covs = np.empty(shape=(n,t))
        mse_y = np.empty(shape=(n,n,t))
        loglik = np.empty(shape=(t,1))

        h00 = np.zeros(shape=(r,1))
        P00 = np.eye(r)

        for i in range(t):

            y_t = y_normal[:,[i]]

            # masking

            mark = marker[:,[i]]
            Hm = mark * H.T
            Rm = np.diag((1-mark).flatten())

            #  predict
            
            h10 = F @ h00
            P10 = F @ P00 @ F.T + Q

            #  update 
            
            y_forecasted = Hm @ h10
            v = y_t - y_forecasted
            S = Hm @ P10 @ Hm.T + Rm 
            K = P10 @ Hm.T @ np.linalg.inv(S)

            h11 = h10 + K @ v
            P11 = P10 - K @ Hm @ P10

            h00 = h11
            P00 = P11

            sign, logdet = np.linalg.slogdet(S)
            loglik_value = (-0.5 * (logdet + v.T @ np.linalg.inv(S) @ v))[0,0]

            mse = H.T @ P10 @ H

            states[:,[i]] = h10
            Ps[:,:,i] = P10
            states_filter[:,[i]] = h11
            covs[:,[i]] = H.T @ h10
            filtered_covs[:,[i]] = H.T @ h11
            mse_y[:,:,i] = mse
            loglik[i,0] = loglik_value

        return states.T, Ps, states_filter.T, covs.T,filtered_covs.T, mse_y, loglik
    

    def ll_estimation(self, startval=None):

        if startval != None:
            x = startval
        
        else:
            x = self.startval

        def ofn(parameters):

           _, _, _, _, _, _, loglik = self._kalman_filter(params=parameters)

           neg_ll = -np.sum(loglik[20:,0])

           return neg_ll
        
        res = minimize(fun= ofn, x0 = x,method='trust-constr',options={'maxiter': 2000,'xtol': 1e-8})

        print(f'Minimization success:{res.success} due to {res.message}')

        self.est_results = res

    
    def recursion(self, x):

        self.F, self.Q, self.H, _ = matrices(x)

        self.states, self.Ps, self.states_filter, self.covs,self.filtered_covs, self.mse_y, self.loglik = self._kalman_filter(params = x)

        self.innovations = self.data.to_numpy() - self.covs

    
    def forecast(self, periods):

        if not hasattr(self, 'states_filter'):
            raise RuntimeError("recursion() must be run before forecast()")

        h = self.states_filter[[-1],:].reshape(-1,1)

        y_forecasted = np.zeros(shape=(self.n,periods))

        for i in range(periods):

            h_forecast = self.F @ h

            y_forecasted[:,[i]] = self.H.T @ h_forecast

            h = h_forecast

        return y_forecasted.T







        

        






        




