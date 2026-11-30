from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data"
apartments = pd.read_csv(DATA / "apartments.csv")

# Use & and not "and" for logical operations.
big = apartments[
    (apartments["living_area"] > 100) & (apartments["elevator"] == "yes")
]
print(f"Large apartments with an elevator:\n{len(big)}")

# "price" with lowercase "p"
cheap = apartments[apartments["price"] < 1_000_000]
print(f"\nApartments under 1,000,000:\n{len(cheap)}")

# Put parentheses around each condition, or "TypeError: unsupported operand type(s) for &: 'int' and 'StringArray'"
old = apartments[
    (apartments["year_built"] < 1920) & (apartments["district"] == "Linné")
]
print(f"\nOld apartments in Linné:\n{len(old)}")