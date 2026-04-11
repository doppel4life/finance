import numpy as np
import polars as pl
from scipy.optimize import minimize

import port_stats as ps

target_annual_ret = 0.12
target_daily_ret = np.exp( np.log(1+target_annual_ret)/252) - 1
    
constraints = [{'type': 'eq', 'fun': lambda w: np.sum(w) - 1},
{'type' : 'eq', 'fun' : lambda w: np.dot(w, ps.ldf_rets_mean) - target_daily_ret }]

bounds = tuple((0, 1) for _ in range(len(ps.tickers)))

try :

    opt_weights = minimize(fun = ps.port_var,
            x0 = ps.weights,
            args = (ps.cov),
            method="SLSQP",
            constraints=constraints,
            bounds=bounds,
            tol=1e-10)
    
except Exception as err :
    print(err)

if __name__ == "__main__" :
    print(f"Optimal weights = {opt_weights.x}")
    print(f"Minimal var = {opt_weights.fun}")
