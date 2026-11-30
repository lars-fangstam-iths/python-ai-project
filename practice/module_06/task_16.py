from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

# Each line in agg makes one column.
districts_table = apartments.groupby("district").agg(
    count=("listing_id", "count"),
    median_price=("price", "median"),
    median_area=("living_area", "median")
)

print(districts_table)