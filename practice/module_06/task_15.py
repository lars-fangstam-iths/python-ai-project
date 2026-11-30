from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

district_median = apartments.groupby("district")["price"].median().sort_values()

print(district_median)