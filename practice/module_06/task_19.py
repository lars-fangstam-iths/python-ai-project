from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

# Will not be correct because file is separated by semicolons
apartments = pd.read_csv(DATA / "apartments_excel.csv")

print(apartments.shape)
print(apartments.columns)
print(len(apartments))
print(apartments.head(3))
