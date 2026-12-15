from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Scatter Plot, Color by Elevator

fig, ax = plt.subplots()
sns.scatterplot(
    # x=apts["living_area"],
    # y=apts["price"] / 1_000_000,
    # hue=apts["elevator"],
    # ax=ax,
    # or:
    data=apts,
    x="living_area",
    y="price",
    hue="elevator", # hue gives each value its own color, and Seaborn adds a legend.
    alpha=0.6,
    ax=ax,
)
ax.set_title("Price and living area, colored by elevator")
ax.set_xlabel("Living area (square meters)")
ax.set_ylabel("Price (million SEK)")

fig.savefig(PRACTICE / "figures" / "task_11.png", bbox_inches="tight")
print("Saved practice/figures/task_11.png")