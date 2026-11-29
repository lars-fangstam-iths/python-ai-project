from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

apartments["price_per_sqm"] = (apartments["price"] / apartments["living_area"]).round()

print(apartments[["listing_id", "living_area", "price", "price_per_sqm"]].head())