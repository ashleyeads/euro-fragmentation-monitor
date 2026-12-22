import pandas as pd
import statsmodels.formula.api as smf

panel = pd.read_csv("data/panel.csv")
panel = panel.dropna()

model = smf.ols("spread ~ balance + debt + growth + stress", data=panel).fit()

print("R-squared:", round(model.rsquared, 3))
print()
print("coeffcients:")
print(model.params.round(2))
print()
print("t-statistics:")
print(model.tvalues.round(1))

panel["fair_value"] = model.fittedvalues.round(1)
panel["unexplained"] = model.resid.round(1)

latest = panel[panel["month"] == panel["month"].max()]
print()
print(latest[["country", "spread", "fair_value", "unexplained"]])

panel.to_csv("data/results.csv", index=False)