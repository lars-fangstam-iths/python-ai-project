from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

raw = pd.read_csv(DATA / "apartments_raw.csv")

# print(len(raw))

# Step 1: Look before you clean.
# print(raw.duplicated().sum())

# Step 2: Clean, one step at a time.

# Title: new york = New York.
# Capitalize: new york = New york.
# print(raw["district"].value_counts())
# raw["district"] = raw["district"].str.strip().str.title()
# print(raw["district"].value_counts())

# Missing values for each column:
# print(raw.isna().sum())
# print(raw.duplicated().sum())

print(f"Elevator values: {raw['elevator'].unique()}")
raw["elevator"] = raw["elevator"].fillna("unknown")
print(f"Elevator values: {raw['elevator'].unique()}")

# Step 3: ---

# Step 4: Save file.

raw.to_csv(DATA / "apts_cleaned_test.csv", index=False)
