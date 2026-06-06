import numpy as np
from scipy.optimize import minimize

import port_stats as ps
    
def calc_weights(target_annual_ret : float , conf_lvl : float = 0.95) :

    target_daily_ret = np.exp( np.log(1+target_annual_ret)/252) - 1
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

    result = opt_weights.x
    risk = ps.annual_risk(opt_weights.x, ps.cov, ps.ldf_rets_mean_ar, confidence_level= conf_lvl)
    return result, risk
    
if __name__ == "__main__" :
    target_annual_ret = 0.08
    calc_weights_res = calc_weights(target_annual_ret)
    print(f"Optimal weights = {calc_weights_res[0]}\n")
    print(f"Annual value at risk = {calc_weights_res[1]}")
