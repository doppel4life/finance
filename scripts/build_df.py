import os
import yfinance as yf

from datetime import date

period = "5y"

tickers_core = ["ESE.PA","PTP5.PA","CW8.PA","EWLD.PA"]
tickers_growth = ["PANX.PA", "PUW.PA", "UST.PA"]
tickers_div = ["PTSE.PA", "PAEEM.PA", "PX1.PA", "MSE.PA", "EESM.PA", "MVAL.PA"]
tickers_lever = ["LVC.PA", "CL2.PA", "SHC.PA"]

tickers = tickers_core + tickers_growth + tickers_div + tickers_lever

parent_repo = os.path.abspath(os.path.join(os.getcwd(), os.pardir))
price_df_repo = os.path.join(parent_repo, "Tickers_price_datframes")
os.makedirs(price_df_repo, exist_ok=True)

price_df_file = os.path.join(price_df_repo, f"{date.today()}_tickers_price_df.parquet")
def save_tickers (tickers) :
    print(f"tickers : {tickers}\n")

    pd_df_productPrices = yf.download(tickers, period= period)["Close"]

    print(type(pd_df_productPrices))
    print(pd_df_productPrices.head(10))

    try :
        pd_df_productPrices.to_parquet(price_df_file, engine= "pyarrow")
        print(f"datframe saved as {price_df_file}")
    except Exception as err :
        print(f"an error occured : {err}")

if __name__ == "__main__" :
    save_tickers(tickers)
