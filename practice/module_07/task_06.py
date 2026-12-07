from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

raw = pd.read_csv(DATA / "apartments_raw.csv")

missing_values = raw.isna().sum()
print(f"Missing values:\n{missing_values}")
# living_area has 35 missing values, elevator has 20 missing values.
# Values 0 and -1 does not count as missing by isna.