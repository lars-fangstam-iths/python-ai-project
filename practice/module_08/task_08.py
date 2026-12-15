from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Bar Chart per District, Horizontal Bars

median_price = apts.groupby("district")["price"].median().sort_values()

# print(median_price)
# district
# Angered     1641000.0
# Frölunda    1984000.0
# Örgryte     3220500.0
# Majorna     3355000.0
# Linné       4002500.0
# Centrum     4196000.0
# Name: price, dtype: float64

fig, ax = plt.subplots()
ax.barh(median_price.index, median_price.values / 1_000_000)
ax.set_title("Centrum has the highest median price")
# ax.set_ylabel("District")
ax.set_xlabel("Median price (million SEK)")
fig.savefig(PRACTICE / "figures" / "task_08.png", bbox_inches="tight")
print("Saved practice/figures/task_08.png")