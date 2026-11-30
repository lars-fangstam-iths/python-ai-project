from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")
districts = pd.read_csv(DATA / "districts.csv")

tables_merged = apartments.merge(districts, on="district")

shape = tables_merged.shape
cols = tables_merged[["listing_id", "district", "distance_to_center_km", "tram"]].head()

print(shape)
print(tables_merged.head())
print(cols)