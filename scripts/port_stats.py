import os
import numpy as np
import polars as pl
from scipy.stats import norm

tickers = ["ESE.PA", "PANX.PA", "LVC.PA", "PTP5.PA", "CW8.PA", "EWLD.PA"]
weights = np.array([1/len(tickers) for i in range(len(tickers))])

parent_repo = os.path.abspath(os.path.join(os.getcwd(), os.pardir))
source_df_dir = os.path.join(parent_repo, "Tickers_price_datframes")
source_df_file = "2026-05-01_tickers_price_df.parquet"
source_df_path = os.path.join(source_df_dir, source_df_file)

def make_lazy_df(source_df_path : str, tickers : list) :
    ldf = pl.scan_parquet(source_df_path)
    ldf_cols = ldf.collect_schema().names()
    cols = [ticker for ticker in tickers if ticker in ldf_cols]
    ldf_o = ldf.select(cols)
    return ldf_o

def cov_matrix (ldf : pl.LazyFrame , tickers : list):
    return np.cov(ldf.select(tickers).collect().to_numpy(), rowvar=False)

def port_var (weights : np.ndarray, cov : np.ndarray) -> float :
    return np.dot(weights, np.dot(cov, weights))

def annual_risk (weights: np.ndarray,
                cov: np.ndarray, 
                mean_rets: np.ndarray, 
                confidence_level: float = 0.95) -> float:
    p_var = port_var(weights, cov)
    p_stdv = np.sqrt(p_var)
    p_ret = np.dot(weights, mean_rets)

    z_score = norm.ppf(confidence_level)

    annual_val_at_risk = (z_score * p_stdv * np.sqrt(252)) - (p_ret * 252)

    return annual_val_at_risk

def port_ret (weights : np.ndarray, mean_rets : np.ndarray) -> float :
    return np.dot(weights, mean_rets)

def neg_port_ret (weights : np.ndarray, mean_rets : np.ndarray) -> float :
    return -port_ret(weights, mean_rets)
    
ldf_price = make_lazy_df(source_df_path, tickers).with_columns(pl.all().forward_fill())
ldf_rets_ar = ldf_price.select(
    [((pl.col(t) / pl.col(t).shift(1)) - 1).alias(t)for t in tickers ]
        ).with_columns(pl.all().fill_null(0.0)).slice(1)

ldf_rets_mean_ar = ldf_rets_ar.mean().collect().to_numpy().flatten()

cov = cov_matrix(ldf_rets_ar, tickers)

var = port_var(weights, cov)

if __name__ == "__main__" :
    print(ldf_rets_mean_ar)
