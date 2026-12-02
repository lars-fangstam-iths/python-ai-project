from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

raw = pd.read_csv(DATA / "apartments_raw.csv")

year_built = raw["year_built"].sort_values()
monthly_fee = raw["monthly_fee"].sort_values()
price = raw["price"].sort_values()

# Several year built is 0.
print(f"Year built:\n{year_built}")

# Several fees are -1.
print(f"Monthly fee:\n{monthly_fee}")

# 21m, 22m, and 41m, are very high but not impossible.
print(f"Price:\n{price}")

# Another way of looking at the stats:
print("Describe:")
print(raw[["year_built", "monthly_fee", "price"]].describe())
# Year build min is 0.
# Monthly fee min is -1.
# Price max is very high but not impossible.
