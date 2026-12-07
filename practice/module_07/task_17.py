from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apts = pd.read_csv(DATA / "apartments.csv")

missing_fees = apts["monthly_fee"].isna()
# Missing fees:
# 0      False
# 1      False
#print(f"Missing fees:\n{missing_fees}")
print(f"Missing count: {missing_fees.sum()}") # 19

apts_without_missing_fees = apts[~missing_fees]
print(f"Not missing fees: {len(apts_without_missing_fees)}") # 424

fee_mean = apts_without_missing_fees["monthly_fee"].mean()
print(f"Mean fee: {fee_mean}") # 3437.688679245283
fee_median = apts_without_missing_fees["monthly_fee"].median()
print(f"Median fee: {fee_median}") # 3380.0

# Fill missing fees with the median:
#apts["monthly_fee"] = apts["monthly_fee"].fillna(fee_median)
# Can also do:
fees = apts["monthly_fee"]
apts["monthly_fee"] = fees.fillna(fee_median)

print(f"Missing fees after fill should be 0, and is: {apts['monthly_fee'].isna().sum()}")

