from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

districts = pd.get_dummies(apartments["district"], dtype=int)
apartments = pd.concat([apartments, districts], axis=1)

# One-hot columns:
# One row for each apartment (uses True/False if no setting dtype=int):
#      Angered  Centrum  Frölunda  Linné  Majorna  Örgryte
# 0          0        0         0      1        0        0
# 1          0        0         0      1        0        0
# ..       ...      ...       ...    ...      ...      ...
# 441        0        0         0      0        0        1
# 442        1        0         0      0        0        0
print(f"Districts:\n{districts}")

# Every district added to every apartment row:
#   listing_id  district  living_area  rooms  year_built elevator  monthly_fee    price  Angered  Centrum  Frölunda  Linné  Majorna  Örgryte
# 0      A1242     Linné           74    3.0      1954.0       no       3500.0  3907000    False    False     False   True    False    False
# 1      A1060     Linné           97    4.0      2006.0      yes       5450.0  5642000    False    False     False   True    False    False
# 2      A1216  Frölunda           38    1.0      2010.0  unknown       2010.0  1192000    False    False      True  False    False    False
# 3      A1159   Örgryte           44    1.5      1980.0      yes       1850.0  2163000    False    False     False  False    False     True
# 4      A1051     Linné           71    2.5      1904.0  unknown       2480.0  3719000    False    False     False   True    False    False
print(f"Apartments:\n{apartments.head()}")