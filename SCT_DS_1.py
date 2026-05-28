import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_259579/API_SP.POP.TOTL_DS2_en_csv_v2_259579.csv",
    skiprows=4
)

countries = ["India", "China", "United States", "Indonesia", "Pakistan",
             "Brazil", "Nigeria", "Bangladesh", "Russia", "Ethiopia"]

subset = df[df["Country Name"].isin(countries)][["Country Name", "2023"]].dropna()
subset = subset.rename(columns={"Country Name": "Country", "2023": "Population"})
subset["Population"] = subset["Population"].astype(float)
subset = subset.sort_values("Population", ascending=False)

colors = ["#2196F3", "#4CAF50", "#FF5722", "#9C27B0", "#FF9800",
          "#00BCD4", "#F44336", "#3F51B5", "#009688", "#795548"]

fig, ax = plt.subplots(figsize=(12, 7))

bars = ax.bar(subset["Country"], subset["Population"] / 1e9, color=colors, width=0.6, edgecolor="white", linewidth=0.8)

for bar, val in zip(bars, subset["Population"]):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
            f"{val/1e9:.2f}B", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#333333")

ax.set_title("Top 10 Most Populous Countries (2023)", fontsize=16, fontweight="bold", pad=20)
ax.set_xlabel("Country", fontsize=12, labelpad=10)
ax.set_ylabel("Population (in Billions)", fontsize=12, labelpad=10)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.1f}B"))
ax.set_ylim(0, subset["Population"].max() / 1e9 * 1.15)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=30, ha="right", fontsize=10)
plt.tight_layout()
plt.savefig("task01_population_barchart.png", dpi=150, bbox_inches="tight")
plt.show()
print("Chart saved as task01_population_barchart.png")
