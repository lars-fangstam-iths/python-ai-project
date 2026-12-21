from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

features = apts[["living_area", "rooms"]]
target = apts["price"]
# First three rows of features:     living_area  rooms
# 0         74.0    3.0
# 1         97.0    4.0
# 2         38.0    1.0

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

 # 354 89 354 89
print(len(features_train), len(features_test), len(target_train), len(target_test))

