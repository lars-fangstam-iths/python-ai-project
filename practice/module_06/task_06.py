from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

apartment_per_district = apartments.value_counts("district")
print(apartment_per_district)

apartment_per_district_2 = apartments["district"].value_counts()
print(apartment_per_district_2)
