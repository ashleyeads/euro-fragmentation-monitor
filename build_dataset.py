import pandas as pd

spreads = pd.read_csv("data/spreads.csv")
fund = pd.read_csv("data/fundamentals.csv")

spread_cols = ["spread_IT", "spread_FR", "spread_ES", "spread_PT", "spread_GR"]
spreads = spreads.melt(id_vars="month", value_vars=spread_cols, var_name="country", value_name="spread")
spreads["country"] = spreads["country"].str.replace("spread_", "")

fund["country"] = fund["country"].replace("EL", "GR")

spreads["data_year"] = spreads["month"].str[:4].astype(int) - 1

panel = spreads.merge(fund, left_on=["country", "data_year"], right_on=["country", "year"], how="left")
panel = panel.drop(columns="year")

panel.to_csv("data/panel.csv", index=False)
print(panel[panel["country"] == "FR"].tail(12))