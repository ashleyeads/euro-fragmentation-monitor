import pandas as pd
import matplotlib.pyplot as plt

results = pd.read_csv("data/results_improved.csv")
chart = results.pivot(index="month", columns="country", values="unexplained")

ax = chart[["FR", "BE", "IT"]].plot(figsize=(10, 5), title="Spread not explained by fundamentals (bp)")
ax.axhline(0, color="black", linewidth=0.8)
ax.set_xlabel("")
ax.set_ylabel("basis points")

plt.savefig("charts/unexplained.png", dpi=150, bbox_inches="tight")
plt.show()