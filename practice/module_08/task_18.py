# Fix Two Errors

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

PRACTICE = Path(__file__).parent.parent
apartments = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

fig, ax = plt.subplots()
sns.boxplot(data=apartments, x="district", y="price", ax=ax) # "price" not "Price".
ax.set_title("Price by district")

fig.savefig(PRACTICE / "figures" / "task_18.png", bbox_inches="tight") # This line at the bottom.
print("Saved practice/figures/task_18.png")