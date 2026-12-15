# seaborn bygger på matplotlib, installerar man sns får man plt på köpet.

# import matplotlib.pyplot as plt
# Importera inte hela matplotlib, väldigt stort, vill bara ha pyplot.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# from country_codes import all_noc_codes

DATA = Path(__file__).parent.parent / "data"
FIGURES = Path(__file__).parent.parent / "figures"
print("Data path:", DATA)
print("Figures path:", FIGURES)

athletes = pd.read_csv(DATA / "olympics_dataset_cleaned.csv")

fig, ax = plt.subplots()
sns.boxplot(data=athletes)
ax.set_title("Athletes Data Distribution")

save_path = FIGURES / "lektion_livepass_08.png"
fig.savefig(save_path, bbox_inches="tight")
print(f"Saved {save_path}")