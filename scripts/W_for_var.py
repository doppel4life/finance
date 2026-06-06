import numpy as np
from scipy.optimize import minimize

import port_stats as ps

target_ann_var = 0.05

def calc_weights_max_ret(target_var: float):

    constraints = [
        {'type': 'eq', 'fun': lambda w: np.sum(w) - 1},
        {'type': 'ineq', 'fun': lambda w: target_var - ps.annual_risk(w, ps.cov, ps.ldf_rets_mean_ar)}
    ]

    bounds = tuple((0, 1) for _ in range(len(ps.tickers)))

    opt_weights = minimize(fun=ps.neg_port_ret,
            x0=ps.weights,
            args=(ps.ldf_rets_mean_ar,), 
            method="SLSQP",
            constraints=constraints,
            bounds=bounds,
            tol=1e-10)

    return opt_weights

try :
    opt_weights = calc_weights_max_ret(target_ann_var)
    
    final_annual_ret = ps.port_ret(opt_weights.x, ps.ldf_rets_mean_ar) * 252 
    final_risk = ps.annual_risk(opt_weights.x, ps.cov, ps.ldf_rets_mean_ar)
    
    print(f"Poids optimaux = {opt_weights.x}")
    print(f"Rendement annuel espéré = {final_annual_ret:.2%}")
    print(f"VaR annuelle (95%) = {final_risk:.2%}")

except Exception as err :
    print(f"Erreur : {err}")

