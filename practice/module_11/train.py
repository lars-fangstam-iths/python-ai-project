from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

PRACTICE = Path(__file__).parent.parent
apartments = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# 1. Choose the columns
numbers = ["living_area", "rooms", "year_built", "monthly_fee"]
categories = ["district", "elevator"]
features = apartments[numbers + categories]
target = apartments["price"]

# 2. Build the pipeline from Module 10
preparation = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numbers),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])
model = make_pipeline(
    preparation,
    RandomForestRegressor(max_depth=8, random_state=1),
)

# 3. Test it once
features_train, features_test, target_train, target_test = train_test_split(
    features,
    target,
    test_size=0.2,
    random_state=1,
)
model.fit(features_train, target_train)
test_mae = mean_absolute_error(target_test, model.predict(features_test))
print(f"Test MAE: {test_mae:,.0f} SEK")

# 4. Train on every apartment, and save
model.fit(features, target)
(PRACTICE / "models").mkdir(exist_ok=True)
joblib.dump(model, PRACTICE / "models" / "model.joblib")
print(f"Saved practice/models/model.joblib, trained on {len(features)} apartments")