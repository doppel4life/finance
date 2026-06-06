import build_df as build
import opt_W

new_build : bool = False

period = "5y"

tickers_core = ["ESE.PA","PTP5.PA","CW8.PA","EWLD.PA"]
tickers_growth = ["PANX.PA", "PUW.PA", "UST.PA"]
tickers_div = ["PTSE.PA", "PAEEM.PA", "PX1.PA", "MSE.PA", "EESM.PA", "MVAL.PA"]
tickers_lever = ["LVC.PA", "CL2.PA", "SHC.PA"]

#tickers = tickers_core + tickers_growth + tickers_div + tickers_lever
tickers = ["ESE.PA", "PANX.PA", "LVC.PA", "PTP5.PA", "CW8.PA", "EWLD.PA"]

target_annual_ret : float = 0.08
confidence_level_for_value_at_risk : float = 0.95

if new_build == True :
    build.save_tickers(tickers)

calc_weights_res = opt_W.calc_weights(target_annual_ret, confidence_level_for_value_at_risk)

weight_for_ticker_dict = dict(zip(tickers, calc_weights_res[0]))

for ticker in tickers :
    print(f"opt weight for {ticker} : {weight_for_ticker_dict[ticker]}")

print(f"Annual value at risk = {calc_weights_res[1]}")

