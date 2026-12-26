import pandas as pd

spreads = pd.read_csv("data/spreads.csv")
fund = pd.read_csv("data/fundamentals.csv")

latest = spreads.iloc[-1]
countries = ["IT", "FR", "ES", "PT", "GR", "BE", "AT", "NL", "FI"]
max_surplus = 3.0
inflation = 2.0

rows = []
for c in countries:
    code = "EL" if c == "GR" else c
    f = fund[fund["country"] == code]

    debt = f["debt"].iloc[-1] / 100
    growth = f["growth"].tail(10).median() + inflation
    r = latest[c]

    required = (r - growth) * debt
    breaking_yield = growth + max_surplus / debt
    breaking_spread = (breaking_yield - latest["DE"]) * 100
    current_spread = latest[f"spread_{c}"]

    rows.append({
        "country": c,
        "required_surplus": round(required, 2),
        "current_spread": current_spread,
        "breaking_spread": round(breaking_spread, 1),
        "room_bp": round(breaking_spread - current_spread, 1),
    })

result = pd.DataFrame(rows).sort_values("room_bp")
result.to_csv("data/breaking_point.csv", index=False)
print("Month:", latest["month"])
print(result)