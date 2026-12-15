from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Bar Chart per District

median_price = apts.groupby("district")["price"].median().sort_values()

fig, ax = plt.subplots()
ax.bar(median_price.index, median_price.values)
ax.set_title("Angered is the cheapest district, Centrum is the most expensive")
ax.set_xlabel("District")
ax.set_ylabel("Median price (million SEK)")
fig.savefig(PRACTICE / "figures" / "task_04.png", bbox_inches="tight")
print("Saved practice/figures/task_04.png")