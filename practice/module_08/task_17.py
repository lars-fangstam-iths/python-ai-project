from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent

apts = pd.read_csv(PRACTICE / "data" / "apartments_raw.csv")

# Histogram of Prices, One Large Value Hides the Rest

fig, ax = plt.subplots()
ax.hist(apts["price"] / 1_000_000, bins=30)
ax.set_title("Raw apartment prices")
ax.set_xlabel("Price (million SEK)")
ax.set_ylabel("Number of apartments")

# Three prices with an extra digit squeeze everything else into a few bars on the left.
# The x-axis stretches to 40 million for them. This is one more reason to clean first,
# and to look at a figure before you trust it.
fig.savefig(PRACTICE / "figures" / "task_17.png", bbox_inches="tight")
print("Saved practice/figures/task_17.png")
