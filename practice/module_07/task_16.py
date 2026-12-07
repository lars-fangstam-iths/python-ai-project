from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

raw = pd.read_csv(DATA / "apartments_raw.csv")

print(f"Rows before: {len(raw)}") # 492

# .dropna() removes every row with a missing value in any column.
raw = raw.dropna()

print(f"Rows after: {len(raw)}") # 442