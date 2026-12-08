from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "practice/data"

medalists = pd.read_csv(DATA / "olympics_dataset.csv")

print(f"Rows and columns:\n{medalists.shape}")
print(f"Head:\n{medalists.head()}")
print(f"Tail:\n{medalists.tail()}")

# How many medalists have missing values?
# dropna only catches NaN/None values.
without_missing_value = medalists.dropna()
print(f"Medalists with no missing values:\n{len(without_missing_value)}")
print(f"Medalists with missing values:\n{len(medalists) - len(without_missing_value)}")
# missing_value = medalists.dropna(subset=["living_area", "price"])

# Categories:
# player_id
# Name Sex
# Team
# NOC
# Year
# Season
# City
# Sport
# Event
# Medal

for col in medalists.columns:
    print(f"\n{col}:")
    print(medalists[col].value_counts(dropna=False))