import eurostat

countries = ["DE", "IT", "FR", "ES", "PT", "EL"]

data = eurostat.get_data_df(
    "gov_10dd_edpt1",
    filter_pars={
        "unit": "PC_GDP",
        "sector": "S13",
        "na_item": ["B9", "GD"],
        "geo": countries,
    },
)

data = data.rename(columns={data.columns[4]: "country"})
data = data.drop(columns=data.columns[:3])

long = data.melt(id_vars=["na_item", "country"], var_name="year", value_name="value")

tidy = long.pivot_table(index=["country", "year"], columns="na_item", values="value").reset_index()
tidy = tidy.rename(columns={"B9": "balance", "GD": "debt"})

tidy.to_csv("data/fundamentals.csv", index=False)
print(tidy.groupby("country").tail(1))