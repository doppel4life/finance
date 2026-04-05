import os
import numpy as np
from pandas.core.construction import range_to_ndarray
import polars as pl

tickers = ["ESE.PA", "PANX.PA", "LVC.PA"]
weights = [0.5, 0.35, 0.15]

source_df_dir = os.path.join(os.getcwd(), "Tickers_price_datframes")
source_df_file = "2026-04-05_tickers_price_df.parquet"
source_df_path = os.path.join(source_df_dir, source_df_file)

def make_lazy_df(source_df_path : str, tickers : list) :
    try :
        ldf = pl.scan_parquet(source_df_path)
        ldf_cols = ldf.collect_schema().names()
        cols = [ticker for ticker in tickers if ticker in ldf_cols]
        ldf_o = ldf.select(cols)
        return ldf_o
    except Exception as err :
        return err

def make_return_df (ldf_price : pl.LazyFrame) -> pl.LazyFrame :
    return  ldf_price.select([
        (pl.col(t) / pl.col(t).shift(1) - 1).alias(t) 
        for t in tickers
    ]).drop_nulls()
    
def cov_matrix (ldf : pl.LazyFrame , tickers : list):
    return np.cov(ldf.select(tickers).collect().to_numpy(), rowvar=False)

def port_var (ldf : pl.LazyFrame, tickers : list, weights : list) -> float :
        Arr_w = np.asarray(weights)
        Arr_w_T = np.transpose(Arr_w)
        cov = cov_matrix(ldf, tickers)
        return np.dot(Arr_w_T, np.dot(cov, Arr_w))
    
try :
    ldf_price = make_lazy_df(source_df_path, tickers)
    ldf_rendements = make_return_df(ldf_price)
    Var_PF = port_var(ldf_rendements, tickers, weights)
except Exception as err :
    Var_PF = err

if __name__ == "__main__" :
    print(f"Variance calculée : {Var_PF}")
