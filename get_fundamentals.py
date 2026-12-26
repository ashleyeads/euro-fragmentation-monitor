import eurostat

countries = ["DE", "IT", "FR", "ES", "PT", "EL", "BE", "AT", "NL", "FI"]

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

gdp = eurostat.get_data_df(
    "nama_10_gdp",
    filter_pars={
        "unit": "CLV_PCH_PRE",
        "na_item": "B1GQ",
        "geo": countries,
    },
)

geo_col = [c for c in gdp.columns if c.startswith("geo")][0]
gdp = gdp.rename(columns={geo_col: "country"})
gdp = gdp.drop(columns=["freq","unit","na_item"])

growth = gdp.melt(id_vars="country",var_name="year",value_name="growth")
tidy = tidy.merge(growth, on=["country", "year"], how="left")

tidy.to_csv("data/fundamentals.csv", index=False)
print(tidy.groupby("country").tail(1))