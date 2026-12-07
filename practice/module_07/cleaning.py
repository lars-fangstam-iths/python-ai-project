from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments_raw.csv")

print(f"\nRaw rows: {len(apartments)}")
print(f"Districts raw: {apartments["district"].unique()}")

apartments = apartments.drop_duplicates()

apartments["district"] = apartments["district"].str.strip().str.title()

print(f"\nCleaned rows: {len(apartments)}")
print(f"Districts cleaned: {apartments["district"].unique()}")

# Turn rooms from str into float:
print(f"Current rooms type = {apartments["rooms"].dtype}")
apartments["rooms"] = apartments["rooms"].str.replace(",", ".").astype(float)
print("rooms is now", apartments["rooms"].dtype)

# Turn year_built 0 into NaN:
# 0 before, 28 after cleaning.
missing_before = apartments["year_built"].isna().sum()
print(f"\nMissing year_built values before cleaning: {missing_before}")

apartments["year_built"] = apartments["year_built"].replace(0, pd.NA)

missing_after = apartments["year_built"].isna().sum()
print(f"Missing year_built values after cleaning: {missing_after}")

# Turn monthly_fee -1 into Nan:
# 0 before, 22 after cleaning.
missing_before = apartments["monthly_fee"].isna().sum()
print(f"\nMissing monthly_fee values before cleaning: {missing_before}")

apartments["monthly_fee"] = apartments["monthly_fee"].replace(-1, pd.NA)

missing_after = apartments["monthly_fee"].isna().sum()
print(f"Missing monthly_fee values after cleaning: {missing_after}")

# Find apartments with outliers in price.
print("\nCheck for outliers in price")
q1 = apartments["price"].quantile(0.25)
q3 = apartments["price"].quantile(0.75)
print(f"Q1: {q1:,.0f}")
print(f"Q3: {q3:,.0f}")
upper_limit = q3 + 3 * (q3 - q1)
candidates = apartments[apartments["price"] > upper_limit]
shown = candidates[["listing_id", "district", "living_area", "price"]]

print(f"Upper limit: {upper_limit:,.0f}")
print(f"\nPrices above the limit:\n{candidates}")
print(f"\nPrices above the limit:\n{shown}")

# Remove apartments that are too expensive (the price is wrong):
print(f"\nApartment count before removing outliers: {len(apartments)}")

# price_per_sqm is a list of indexes with a price:
price_per_sqm = apartments["price"] / apartments["living_area"]
#print("price_per_sqm =", price_per_sqm)

# too_high is a list of indexes with a boolean:
too_high = price_per_sqm > 150_000
#print("too_high =", too_high)

apartments = apartments[~too_high] # Tilde means "not".
print(f"\nApartment count after removing outliers: {len(apartments)}")

# If the elevator cell is empty, fill them with "unknown":
#print(f"Elevator values before: {apartments['elevator'].unique()}") # ['no', 'yes', nan]
apartments["elevator"] = apartments["elevator"].fillna("unknown")
#print(f"Elevator values after: {apartments['elevator'].unique()}") # ['no', 'yes', 'unknown']

# Remove apartments without a living_area or a price (dropna removes rows with a missing value):
#print(f"\nApartment count before: {len(apartments)}") # 477
apartments = apartments.dropna(subset=["living_area", "price"])
#print(f"Apartment count after: {len(apartments)}") # 443

# Save cleaned apartments:
apartments.to_csv(DATA / "apartments_clean.csv", index=False)
