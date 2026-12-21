from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# features = apts[["living_area", "rooms"]]
# columns=["district"] tells get_dummies to turn only district into one column per district.
# The other columns stay as they are.
features = pd.get_dummies(
    apts[["living_area", "rooms", "district"]],
    columns=["district"],
    dtype=int,
)
target = apts["price"]

# print(f"Columns:\n{features.columns.tolist()}")
# ['living_area', 'rooms', 'district_Angered', 'district_Centrum', 'district_Frölunda', 'district_Linné', 'district_Majorna', 'district_Örgryte']

# print(f"Features:\n{features.head()}")
#    living_area  rooms  district_Angered  district_Centrum  district_Frölunda  district_Linné  district_Majorna  district_Örgryte
# 0         74.0    3.0                 0                 0                  0               1                 0                 0
# 1         97.0    4.0                 0                 0                  0               1                 0                 0

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = DecisionTreeRegressor(random_state=1)
model.fit(features_train, target_train)
training_mae = mean_absolute_error(target_train, model.predict(features_train))
testing_mae = mean_absolute_error(target_test, model.predict(features_test))

print(f"Training Mae: {training_mae:,.0f} SEK")
print(f"Testing Mae: {testing_mae:,.0f} SEK")
# Guess: The Mae:s will be similar.
# Result: They are quite far apart:
# Training Mae: 46,917 SEK
# Testing Mae: 339,822 SEK

# Overfitting. On the training data the tree misses by 46,917, and on new data by 336,530.
# With no limit, the tree grows until it almost remembers every training apartment.

# Far apart: about seven times more wrong on new apartments.
# A small error on the training data says only that the model remembers what it saw.
# The test data is the one that tells you how it does on apartments it hasn’t seen.



