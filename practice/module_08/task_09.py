from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Two Histograms Side by Side

# Instead of adding column to apts:
# left.hist(apartments["price"] / 1_000_000, bins=30)
apts["price_in_millions"] = apts["price"] / 1_000_000
# Instead of adding column to apts:
# price_per_sqm = apartments["price"] / apartments["living_area"]
# then: right.hist(price_per_sqm, bins=30)
apts["price_per_sqm_ksek"] = (apts["price"] / apts["living_area"]) / 1_000

# figsize=(10, 4) makes the figure 10 by 4 inches.
fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
left.hist(apts["price_in_millions"], bins=30)
right.hist(apts["price_per_sqm_ksek"], bins=30)

left.set_title("Apartment prices")
left.set_xlabel("Price (million SEK)")
left.set_ylabel("Number of apartments")

right.set_title("Apartment prices per sqm")
right.set_xlabel("Price per sqm (thousand SEK)")
# right.set_ylabel("Number of apartments") # Only needed on the left plot.

fig.savefig(PRACTICE / "figures" / "task_09.png", bbox_inches="tight")
print("Saved practice/figures/task_09.png")