from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

apartments["price_per_sqm"] = (apartments["price"] / apartments["living_area"]).round()

lowest_price_per_sqm = apartments.sort_values("price_per_sqm").head(5)

lowest_price_per_sqm.to_csv(DATA / "lowest_price_per_sqm.csv", index=False)

print("Saved")