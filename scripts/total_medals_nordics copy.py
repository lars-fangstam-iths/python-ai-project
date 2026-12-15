from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from country_codes import all_noc_codes

DATA = Path(__file__).parent.parent / "practice/data"
FIGURES = Path(__file__).parent.parent / "practice/figures"

athletes = pd.read_csv(DATA / "olympics_dataset_cleaned.csv")

athletes_nordics = athletes[athletes["NOC"].isin(["DEN", "FIN", "ISL", "NOR", "SWE"])]

# print(len(athletes_nordics)) # 17124

# groupby sorts in alphabetical order
total_medals_per_country = athletes_nordics.groupby("NOC")["Medal"].count()
print(total_medals_per_country)

fig, ax = plt.subplots()
sns.barplot(
    x=total_medals_per_country.index,
    y=total_medals_per_country.values,
    ax=ax,
)
ax.set_title("Sweden has most medals in the Nordics")
ax.set_xlabel("Country")
ax.set_ylabel("Total Medals 1896 - 2024")

save_path = FIGURES / "my_figures" / "total_medal_nordics.png"
fig.savefig(save_path, bbox_inches="tight")
print(f"Saved {save_path}")