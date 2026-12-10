from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Scatter Plot, Fix Overlapping Points

fig, ax = plt.subplots()
ax.scatter(apts["living_area"], apts["price"], s=15, alpha=0.4)
ax.set_title("Bigger apartments are more expensive, but not always")
ax.set_xlabel("Living area (square meters)")
ax.set_ylabel("Price (million SEK)")
fig.savefig(PRACTICE / "figures" / "task_06.png", bbox_inches="tight")
print("Saved practice/figures/task_06.png")