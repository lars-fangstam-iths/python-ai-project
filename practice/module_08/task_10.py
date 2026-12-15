from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Box Plot per District

apts["price_per_sqm_ksek"] = (apts["price"] / apts["living_area"]) / 1_000
order = apts.groupby("district")["price_per_sqm_ksek"].median().sort_values().index

fig, ax = plt.subplots()
sns.boxplot(data=apts, x="district", y="price_per_sqm_ksek",  order=order, ax=ax)
ax.set_title("Price per sqm by District")
ax.set_xlabel("District")
ax.set_ylabel("Price per sqm (thousand SEK)")

# The line in the box is the median, the box the middle half of the apartments,
# and the rings are the prices further out.
fig.savefig(PRACTICE / "figures" / "task_10.png", bbox_inches="tight")
print("Saved practice/figures/task_10.png")