from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")
# print(apartments.info())
apartments.info()

# <class 'pandas.DataFrame'>
# RangeIndex: 443 entries, 0 to 442
# Data columns (total 8 columns):
#  #   Column       Non-Null Count  Dtype
# ---  ------       --------------  -----
#  0   listing_id   443 non-null    str
#  1   district     443 non-null    str
#  2   living_area  443 non-null    int64
#  3   rooms        443 non-null    float64
#  4   year_built   418 non-null    float64 // 418 = missing values
#  5   elevator     443 non-null    str
#  6   monthly_fee  424 non-null    float64 // 424 = missing values
#  7   price        443 non-null    int64
# dtypes: float64(3), int64(2), str(3)
# memory usage: 27.8 KB
# None