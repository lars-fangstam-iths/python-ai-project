from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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
sns.barplot(
    x=median_price.index,
    y=median_price.values / 1_000_000,
    ax=ax,
)
ax.set_ylim(1.4, 4.4)
ax.set_title("Centrum has the highest median price")
ax.set_xlabel("District")
ax.set_ylabel("Median price (million SEK)")

# Centrum looks more than ten times as expensive as Angered.
# The real medians are 4.2 and 1.6 million: 2.6 times.
# The bars are measured from 1.4, not from zero, so their lengths lie.
fig.savefig(PRACTICE / "figures" / "task_13.png", bbox_inches="tight")
print("Saved practice/figures/task_13.png")