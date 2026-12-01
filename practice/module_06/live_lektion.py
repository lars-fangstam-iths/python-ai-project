# Inbyggda standardbibliotek
from pathlib import Path

# Tredjeparts bibliotek
import pandas as pd
# print(pd.__version__)

# Mina egna grejer
###

DATA = Path(__file__).parent.parent / "data"
print(DATA)

districts = pd.read_csv(DATA / "districts.csv")

# DataFrame: Table (2-dimensional)
print("Rows and columns:")
print(districts.shape)

# print("The whole table:")
# print(districts)

# print("Log stuff:")
# print(districts.head(3))

# mean = districts["distance_to_center_km"].mean()
# distance_to_center_km_column: pd.Series = districts["distance_to_center_km"]
# mean = distance_to_center_km_column.mean()
# print(mean)

# close_to_center = distance_to_center_km_column < 5.5
# print(close_to_center)

apartments: pd.DataFrame = pd.read_csv(DATA / "apartments_raw.csv")
# print("Head")
# print(apartments.head())
# print("Tail")
# print(apartments.tail())
# print("Sample")
# print(apartments.sample(5))
# print("Info")
# print(apartments.info())
# print("Describe")
# print(apartments.describe())

print("Missing values per column:")
print(apartments.isna().head())

