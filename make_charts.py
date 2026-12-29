import pandas as pd
import matplotlib.pyplot as plt

results = pd.read_csv("data/results_improved.csv")
# Chart 1: unexplained spread over time for France, Belgium and Italy
chart = results.pivot(index="month", columns="country", values="unexplained")
chart = chart.rename(columns={"FR": "France", "BE": "Belgium", "IT": "Italy"})

ax = chart[["France", "Belgium", "Italy"]].plot(figsize=(10, 5), title="Spread not explained by fundamentals (bp)")
ax.axhline(0, color="black", linewidth=0.8)
ax.set_xlabel("")
ax.set_ylabel("basis points")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)

plt.savefig("charts/unexplained.png", dpi=150, bbox_inches="tight")
plt.show()

# Chart 2: unexplained spread by country in the latest month
names = {"FR": "France", "BE": "Belgium", "NL": "Netherlands", "AT": "Austria",
         "FI": "Finland", "ES": "Spain", "IT": "Italy", "PT": "Portugal"}

latest = results[results["month"] == results["month"].max()].copy()
latest["name"] = latest["country"].map(names)
latest = latest.sort_values("unexplained")

colors = ["tab:blue" if c == "FR" else "lightgrey" for c in latest["country"]]

fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(latest["name"], latest["unexplained"], color=colors)
ax.axvline(0, color="black", linewidth=0.8)

for i, v in enumerate(latest["unexplained"]):
    if v >= 0:
        ax.text(v + 2, i, f"+{v:.1f}", va="center", ha="left")
    else:
        ax.text(v - 2, i, f"{v:.1f}", va="center", ha="right")

ax.set_title("France pays 86 bp more than its fundamentals explain")
ax.set_xlabel("Unexplained spread, basis points (actual minus fair value)")
ax.set_xlim(-50, 100)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(axis="y", length=0)

plt.savefig("charts/unexplained_latest.png", dpi=150, bbox_inches="tight")
plt.show()

# Chart 3: breaking point, current spread vs breaking-point spread
bp = pd.read_csv("data/breaking_point.csv")
names["GR"] = "Greece"
bp["name"] = bp["country"].map(names)
bp = bp.sort_values("room_bp", ascending=False)

colors = ["tab:blue" if c == "IT" else "lightgrey" for c in bp["country"]]

fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(bp["name"], bp["current_spread"], color=colors, label="Current spread")
ax.scatter(bp["breaking_spread"], bp["name"], marker="|", s=300, color="black", label="Breaking point")
ax.hlines(bp["name"], bp["current_spread"], bp["breaking_spread"], colors="grey", linestyles="dotted", linewidth=1)

for i, (brk, room) in enumerate(zip(bp["breaking_spread"], bp["room_bp"])):
    ax.text(brk + 10, i, f"{int(room + 0.5)} bp", va="center")

ax.set_title("Italy has the least room before its debt becomes hard to stabilise")
ax.set_xlabel("Spread over Germany, basis points")
ax.set_xlim(0, 900)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.legend(frameon=False, loc="upper right")

plt.savefig("charts/breaking_point.png", dpi=150, bbox_inches="tight")
plt.show()

r = pd.read_csv("data/results_improved.csv")
print(r[r["country"].isin(["FR", "BE", "IT"])].pivot(index="month", columns="country", values="unexplained").tail(12))