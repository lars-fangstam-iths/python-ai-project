from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apts_raw = pd.read_csv(DATA / "apartments_raw.csv")

print(f"Rows and columns:\n{apts_raw.shape}")
print(f"Head:\n{apts_raw.head()}")