from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

# For rooms column, raw uses comma, clean uses dot, convert to comma.
raw = pd.read_csv(DATA / "apartments_raw.csv", decimal=",")
clean = pd.read_csv(DATA / "apartments_clean.csv")

print(f"Raw rows: {len(raw)}")
print(f"Clean rows: {len(clean)}")

print(f"\nRaw shape:\n{raw.shape}")
print(f"\nClean shape:\n{clean.shape}")

same = clean.equals(raw)
print(f"\nSame: {same}") # True or False
equal = clean.equals(raw.astype(clean.dtypes))
print(f"Equal: {equal}") # True or False

