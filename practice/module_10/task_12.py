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

data = pd.read_csv(PROJECT / "practice" / "data" / "apartments_clean.csv")


numbers = ["living_area", "rooms", "year_built", "monthly_fee"]
categories = ["district", "elevator"]
features = data[numbers + categories]
target = data["price"] > 5_000_000

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1, stratify=target
)

preparation = ColumnTransformer([
    (
        "numbers",
        make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
        numbers,
    ),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])

# Add class_weight="balanced" so each expensive apartment counts more in training.
model = make_pipeline(preparation, LogisticRegression(max_iter=1000, class_weight="balanced"))
model.fit(features_train, target_train)
predictions = model.predict(features_test)

score_precision = precision_score(target_test, predictions)
score_recall = recall_score(target_test, predictions)
print(f"Precision: {score_precision:.2f}")
print(f"Recall: {score_recall:.2f}")
print(confusion_matrix(target_test, predictions))

# Precision: 0.50
# Recall: 1.00

# [[65 12]
#  [ 0 12]]

# Now it finds all 12: recall 1.00. The price is 12 false alarms: precision drops
# to 0.50. Which version is better depends on what a miss costs, and what a false alarm costs.

# class_weight="balanced" makes each expensive apartment count more while the model trains,
# in proportion to how few they are. A miss on a rare expensive apartment then costs
# the model as much as several misses on cheap ones.
