from pathlib import Path

import pandas as pd

PRACTICE = Path(__file__).parent.parent
data = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

target = data["price"] > 5_000_000

print(f"Apartments over 5 million:\n{target.sum()}")
print(f"\nAll apartments:\n{len(target)}")
print(f"\nShare over 5 million:\n{target.mean():.1%}")
