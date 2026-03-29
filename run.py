import numpy as np
import pandas as pd
import yfinance as yf

df = yf.download("ESE.PA", period="1y")
print(df.columns)

df_close = df["Close"].dropna()
print(f"\n df_close : {df_close.head(3)}\n")

L_prix = df_close.to_numpy()
print(len(L_prix))

#frais de courtage
c = 0.005

#Taux de prélèvemenst sociaux 
Tx_ps = 0.0172 

r_log1y_fc = np.log( (L_prix[-1]*(1-c)) / (L_prix[0]*(1+c)))
r_log1y_net = np.log( 1 + (np.exp(r_log1y_fc) -1) * (1 - Tx_ps))

R_1y_net = np.exp(r_log1y_net)
print(R_1y_net)
