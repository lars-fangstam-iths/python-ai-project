from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apts_raw = pd.read_csv(DATA / "apartments_raw.csv")

duplicates = apts_raw.duplicated()

# There are 12 duplicate rows:
print(f"Duplicate count: {duplicates.sum()}")
# Shorter:
print(apts_raw.duplicated().sum())
