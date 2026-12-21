from pathlib import Path
import pandas as pd

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

expensive = apts["price"] > 6_000_000

# print("expensive", expensive)
# 0      False
# 1      False
# 2      False
# ...

# .sum() counts the True, and .mean() gives their share.
print(f"Expensive apartments:\n{expensive.sum()}")
print(f"\nAll apartments:\n{len(apts)}")
print(f"\nShare over 6 million:\n{expensive.mean():.1%}")