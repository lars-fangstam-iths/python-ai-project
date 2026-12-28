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

model = make_pipeline(preparation, LogisticRegression(max_iter=1000))
model.fit(features_train, target_train)
predictions = model.predict(features_test)

score_precision = precision_score(target_test, predictions)
score_recall = recall_score(target_test, predictions)
print(f"Precision: {score_precision:.2f}")
print(f"Recall: {score_recall:.2f}")
print(confusion_matrix(target_test, predictions))

# Precision: 0.69
# Recall: 0.75

# [[73  4]
#  [ 3  9]]

# Precision 0.69: of the 13 the model calls expensive (4 + 9, the second column
# of Task 10’s matrix), 9 are: 9 / 13.

# Recall 0.75: of the 12 that are expensive (3 + 9, the second row),
# it finds 9: 9 / 12.