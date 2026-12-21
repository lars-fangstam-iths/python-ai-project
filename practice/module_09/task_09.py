from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

features = pd.get_dummies(
    apts[["living_area", "rooms", "district"]],
    columns=["district"],
    dtype=int,
)
target = apts["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = DecisionTreeRegressor(max_depth=4, random_state=1)
model.fit(features_train, target_train)
training_mae = mean_absolute_error(target_train, model.predict(features_train))
testing_mae = mean_absolute_error(target_test, model.predict(features_test))

print(f"Training Mae: {training_mae:,.0f} SEK")
print(f"Testing Mae: {testing_mae:,.0f} SEK")

# With max depth 4:
# (Smaller difference, but worse MAE)
# (4 levels is too simple for this data, and the tree now underfits.)
# Training Mae: 446,737 SEK
# Testing Mae: 459,659 SEK

# Without max depth:
# Training Mae: 46,917 SEK
# Testing Mae: 336,530 SEK
