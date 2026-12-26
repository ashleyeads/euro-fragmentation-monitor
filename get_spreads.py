import pandas as pd
import matplotlib.pyplot as plt

def get_10y_yield(country):
    url = ( "https://data-api.ecb.europa.eu/service/data/IRS/"
        f"M.{country}.L.L40.CI.0000.EUR.N.Z?format=csvdata"
    )
    data = pd.read_csv(url)
    data = data[["TIME_PERIOD", "OBS_VALUE"]]
    data.columns = ["month", country]
    return data.set_index("month")

countries = ["IT", "FR", "ES", "PT", "GR", "BE", "AT", "NL", "FI"]

yields = get_10y_yield("DE")
for c in countries:
    yields = yields.join(get_10y_yield(c))

for c in countries:
    yields[f"spread_{c}"] = ((yields[c] - yields["DE"]) * 100).round(1)   

yields = yields.loc["2001-01":] 
yields.to_csv("data/spreads.csv")

print(yields.tail(12))

yields.filter(like="spread_").plot(title="10-year spreads vs Germany (bp)")
plt.savefig("charts/spreads.png", dpi=150, bbox_inches="tight")
plt.show( )
