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

italy = get_10y_yield("IT")
germany = get_10y_yield("DE") 
france = get_10y_yield("FR")

yields = italy.join(germany).join(france)
yields["spread_it_bp"] = (yields["IT"] - yields["DE"]) * 100
yields["spread_fr_bp"] = (yields["FR"] - yields["DE"]) * 100

print(yields.tail(12))

yields[["spread_it_bp", "spread_fr_bp"]].plot(title="Italy and France vs Germany: 10-year spread (bp)")
plt.show( )
