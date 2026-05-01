import numpy as np
from scipy.optimize import minimize

import port_stats as ps

target_annual_ret = 0.08
target_daily_ret = np.exp( np.log(1+target_annual_ret)/252) - 1
    
def calc_weights(target_daily_ret : float ) :

    constraints = [{'type': 'eq', 'fun': lambda w: np.sum(w) - 1},
    {'type' : 'ineq', 'fun' : lambda w: np.dot(w, ps.ldf_rets_mean_ar) - target_daily_ret }]

    bounds = tuple((0, 1) for _ in range(len(ps.tickers)))

    opt_weights = minimize(fun = ps.port_var,
            x0 = ps.weights,
            args = (ps.cov,),
            method="SLSQP",
            constraints=constraints,
            bounds=bounds,
            tol=1e-10)

    return opt_weights
    
try :
    opt_weights = calc_weights(target_daily_ret)
    risk = ps.annual_risk(opt_weights.x, ps.cov, ps.ldf_rets_mean_ar)
    print(f"Optimal weights = {opt_weights.x}\n")
    print(f"Minimal var = {opt_weights.fun}\n")
    print(f"Annual value at risk = {risk}")

except Exception as err :
    opt_weights = err
    print(f"error : {err}")

