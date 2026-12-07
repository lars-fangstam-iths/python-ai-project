from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

print(f"Missing before fill: {apartments['monthly_fee'].isna().sum()}")

apartments["monthly_fee"] = apartments["monthly_fee"].fillna(0)

print(f"Missing after fill: {apartments['monthly_fee'].isna().sum()}")