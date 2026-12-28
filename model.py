import pandas as pd
import statsmodels.formula.api as smf

panel = pd.read_csv("data/panel.csv")
panel = panel.dropna(subset=["spread", "balance", "debt", "growth", "stress", "ecb_rate"])

model = smf.ols("spread ~ balance + debt + growth + stress", data=panel).fit()

print("R-squared:", round(model.rsquared, 3))
print()
print("coefficients:")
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

recent = panel[(panel["month"] >= "2014-01") & (panel["country"] != "GR")].copy()

recent["cluster"] = recent["country"] + recent["data_year"].astype(str)

model2 = smf.ols("spread ~ balance + debt + growth + stress + ecb_rate + C(country)", data=recent).fit(cov_type="cluster", cov_kwds={"groups": recent["cluster"]})

print()
print("=== Improved model: 2014 onwards, country fixed effects ===")
print("R-squared:", round(model2.rsquared, 3))
print()
print(model2.params.round(2))
print()
print(model2.tvalues.round(1))

recent["fair_value"] = model2.fittedvalues.round(1)
recent["unexplained"] = model2.resid.round(1)

latest2 = recent[recent["month"] == recent["month"].max()]
print()
print(latest2[["country", "spread", "fair_value", "unexplained"]])

recent.to_csv("data/results_improved.csv", index=False)

# Out-of-sample test: estimate only up to December 2025, then predict 2026
train = recent[recent["month"] <= "2025-12"]
model3 = smf.ols("spread ~ balance + debt + growth + stress + ecb_rate + C(country)", data=train).fit(cov_type="cluster", cov_kwds={"groups": train["cluster"]})

test = recent[recent["month"] >= "2026-01"].copy()
test["fair_value_oos"] = model3.predict(test).round(1)
test["unexplained_oos"] = (test["spread"] - test["fair_value_oos"]).round(1)

latest3 = test[test["month"] == test["month"].max()]
print()
print("=== Out-of-sample: estimated to Dec 2025, predicting 2026 ===")
print(latest3[["country", "spread", "fair_value_oos", "unexplained_oos"]])

test.to_csv("data/results_out_of_sample.csv", index=False)