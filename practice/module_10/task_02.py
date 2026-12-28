from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PROJECT = Path(__file__).parent.parent.parent
# print("PROJECT", PROJECT)
data = pd.read_csv(PROJECT / "practice" / "data" / "apartments_clean.csv")


# numbers + categories joins the two lists into one, so features gets all six columns.
numbers = ["living_area", "rooms", "year_built", "monthly_fee"]
categories = ["district", "elevator"]
features = data[numbers + categories]
target = data["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

# The missing years and fees are filled in inside the pipeline, with medians from the training data.
preparation = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numbers),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])


model = make_pipeline(preparation, LinearRegression())
model.fit(features_train, target_train)

# "year_built": [None] is Python’s “nothing here”. The pandas package makes it a missing value,
# and the SimpleImputer fills it in with the median it learned from the training data.

# The district is text, and the year is missing. The pipeline prepares both the way it prepared
# the training data. No one-hot columns by hand.

test_apt = pd.DataFrame({
    "living_area": [70],
    "rooms": [3.0],
    "year_built": [None],
    "monthly_fee": [3500],
    "district": ["Majorna"],
    "elevator": ["yes"],
})

predictions = model.predict(test_apt)

print(f"Linear regression prediction for test apartment:\n{predictions[0]:,.0f} SEK\n")
