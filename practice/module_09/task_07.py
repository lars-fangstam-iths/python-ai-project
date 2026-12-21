from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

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

print(f"Features:\n{features.head()}")
#    living_area  rooms  district_Angered  district_Centrum  district_Frölunda  district_Linné  district_Majorna  district_Örgryte
# 0         74.0    3.0                 0                 0                  0               1                 0                 0
# 1         97.0    4.0                 0                 0                  0               1                 0                 0

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = LinearRegression()
model.fit(features_train, target_train)
predictions = model.predict(features_test)
mae = mean_absolute_error(target_test, model.predict(features_test))

print(f"Columns:\n{features.columns.tolist()}")
# ['living_area', 'rooms', 'district_Angered', 'district_Centrum',
# 'district_Frölunda', 'district_Linné', 'district_Majorna', 'district_Örgryte']
print(f"Mae: {mae:,.0f} SEK")
# 365,052 SEK


