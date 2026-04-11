import os
import numpy as np
import polars as pl

tickers = ["ESE.PA", "PANX.PA", "LVC.PA"]
weights = np.array([0.5, 0.35, 0.15])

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

def port_var (weights : np.ndarray, 
    cov : np.ndarray) -> float :

        W_T = np.transpose(weights)
        return np.dot(W_T, np.dot(cov, weights))
    
try :
    ldf_price = make_lazy_df(source_df_path, tickers)
    ldf_rets = ldf_price.select([(pl.col(t) / pl.col(t).shift(1) - 1).alias(t) for t in tickers ]).drop_nulls()

    ldf_rets_mean = ldf_rets.mean().collect().to_numpy().flatten()
    
    cov = cov_matrix(ldf_rets, tickers)

    var = port_var(weights, cov)

except Exception as err :
    print(err)

if __name__ == "__main__" :
    print(ldf_rets_mean)
