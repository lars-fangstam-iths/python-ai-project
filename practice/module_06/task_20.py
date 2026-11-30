from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

# Split on semicolen
apartments = pd.read_csv(DATA / "apartments_excel.csv", sep=";", decimal=",")

print(apartments.shape)
print(apartments.columns)
print(len(apartments))
print(apartments[["district", "rooms", "price"]].head(3))
