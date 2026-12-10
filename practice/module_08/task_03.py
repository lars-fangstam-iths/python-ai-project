from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Histogram of Living Area

fig, ax = plt.subplots()
ax.hist(apts["living_area"], bins=25)
ax.set_title("Apartment sizes in Gothenburg")
ax.set_xlabel("Living area (square meters)")
ax.set_ylabel("Number of apartments")
fig.savefig(PRACTICE / "figures" / "task_03.png", bbox_inches="tight")
print("Saved practice/figures/task_03.png")