import pandas as pd

spreads = pd.read_csv("data/spreads.csv")
fund = pd.read_csv("data/fundamentals.csv")

spread_cols = [c for c in spreads.columns if c.startswith("spread_")]
spreads = spreads.melt(id_vars="month", value_vars=spread_cols, var_name="country", value_name="spread")
spreads["country"] = spreads["country"].str.replace("spread_", "")

fund["country"] = fund["country"].replace("EL", "GR")

spreads["data_year"] = spreads["month"].str[:4].astype(int) - 1

panel = spreads.merge(fund, left_on=["country", "data_year"], right_on=["country", "year"], how="left")
panel = panel.drop(columns="year")

ciss = pd.read_csv("https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata")
ciss = ciss[["TIME_PERIOD", "OBS_VALUE"]]
ciss.columns = ["date", "stress"]
ciss["month"] = ciss["date"].str[:7]
ciss = ciss.groupby("month")["stress"].mean().round(3).reset_index()

panel = panel.merge(ciss, on="month", how="left")

rate = pd.read_csv("https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata")
rate = rate[["TIME_PERIOD", "OBS_VALUE"]]
rate.columns = ["date", "ecb_rate"]
rate["month"] = rate["date"].str[:7]
rate = rate.groupby("month")["ecb_rate"].last()

months = sorted(set(rate.index) | set(panel["month"]))
rate = rate.reindex(months).ffill()
rate = rate.rename_axis("month").reset_index()

panel = panel.merge(rate, on="month", how="left")

panel.to_csv("data/panel.csv", index=False)
print(panel[panel["country"] == "FR"].tail(12))
print(panel.isna().sum())