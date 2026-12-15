from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from country_codes import all_noc_codes

DATA = Path(__file__).parent.parent / "practice/data"
FIGURES = Path(__file__).parent.parent / "practice/figures"

athletes = pd.read_csv(DATA / "olympics_dataset_cleaned.csv")

athletes_total_medals = athletes.groupby("Name")["Medal"].count()

top_ten_athletes = athletes_total_medals.sort_values(ascending=False).head(10)

print(top_ten_athletes)

fig, ax = plt.subplots()
sns.barplot(
    x=top_ten_athletes.values,
    y=top_ten_athletes.index,
    ax=ax,
)
ax.set_title("John Jr is the greatest")
ax.set_xlabel("Medals")
ax.set_ylabel("Athlete")

save_path = FIGURES / "my_figures" / "most_individual_medals_over_time.png"
fig.savefig(save_path, bbox_inches="tight")
print(f"Saved {save_path}")


# Getting players by player_id instead of Name.
# No one has more than 9 medals if sorting by player_id.

# athletes_total_medals = athletes.groupby("player_id")["Medal"].count()

# top_ten_athletes = athletes_total_medals.sort_values(ascending=False).head(10)

# athletes_total_medals = athletes.groupby("player_id").agg({
#     "Medal": "count",
#     "Name": "first",
# }).rename(columns={"Medal": "Medal_Count"})

# # top_ten_athletes = athletes_total_medals.sort_values(ascending=False).head(10)
# top_ten_athletes = athletes_total_medals.nlargest(10, "Medal_Count")

# print(top_ten_athletes)

# fig, ax = plt.subplots()
# sns.barplot(
#     x=top_ten_athletes["Medal_Count"].values,
#     y=top_ten_athletes["Name"].values,
#     ax=ax,
# )