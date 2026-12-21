from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

apts = apts.dropna(subset=["monthly_fee"])

features = pd.get_dummies(
    apts[["living_area", "monthly_fee", "district"]],
    columns=["district"],
    dtype=int,
)
target = apts["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = KNeighborsRegressor()
model.fit(features_train, target_train)
predictions = model.predict(features_test)
baseline = [target_train.median()] * len(target_test)
test_mae = mean_absolute_error(target_test, predictions)

print(f"Baseline MAE: {mean_absolute_error(target_test, baseline):,.0f} SEK")
print(f"K-NN MAE, not scaled: {test_mae:,.0f} SEK")

# Baseline MAE: 1,175,824 SEK
# K-NN MAE, not scaled: 1,105,031 SEK