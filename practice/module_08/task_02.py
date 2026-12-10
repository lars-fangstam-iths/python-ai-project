from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Histogram of Prices

fig, ax = plt.subplots()
ax.hist(apts["price"], bins=30)
ax.set_title("Apartment costs in Gothenburg")
ax.set_xlabel("Price (million SEK)")
ax.set_ylabel("Number of apartments")
fig.savefig(PRACTICE / "figures" / "task_02.png", bbox_inches="tight")
print("Saved practice/figures/task_02.png")