from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

mean_price= apartments["price"].mean()
print(mean_price)

median_price = apartments["price"].median()
print(median_price)
