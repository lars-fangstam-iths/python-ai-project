from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

raw = pd.read_csv(DATA / "apartments_raw.csv")

counted_districts = raw["district"].value_counts()
print(f"Counted districts before cleaning:\n{counted_districts}")

cleaned = raw["district"].str.strip()
counted_cleaned = cleaned.value_counts()
print(f"Counted districts after cleaning:\n{counted_cleaned}")

print(f"{len(raw['district'].unique())} districts after before cleaning.")
print(f"{len(cleaned.unique())} districts after cleaning.")
