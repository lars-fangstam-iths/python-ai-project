from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PRACTICE = Path(__file__).parent.parent
print(f"Data path: {PRACTICE}")

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Histogram of Monthly Fees

fig, ax = plt.subplots()
# sns.histplot(apts["monthly_fee"], bins=25
# or:
sns.histplot(
    data=apts,
    x="monthly_fee",
    bins=30,
    ax=ax
)
ax.set_title("Monthly Fees")
ax.set_xlabel("Monthly fee (SEK)")
ax.set_ylabel("Number of apartments")

# The rows with a missing fee are left out of the histogram.
fig.savefig(PRACTICE / "figures" / "task_12.png", bbox_inches="tight")
print("Saved practice/figures/task_12.png")