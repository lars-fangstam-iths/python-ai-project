from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, classification_report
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

matrix = confusion_matrix(target_test, predictions)
score_precision = precision_score(target_test, predictions)
score_recall = recall_score(target_test, predictions)
report = classification_report(target_test, predictions)
print(f"Matrix:\n{matrix}")
print(f"\nPrecision: {score_precision:.2f}")
print(f"\nRecall: {score_recall:.2f}")
print(f"\nClassification Report:\n{report}")

# Matrix:
# [[73  4]
#  [ 3  9]]

# Precision: 0.69

# Recall: 0.75

# Classification Report:
#               precision    recall  f1-score   support

#        False       0.96      0.95      0.95        77
#         True       0.69      0.75      0.72        12

#     accuracy                           0.92        89
#    macro avg       0.83      0.85      0.84        89
# weighted avg       0.92      0.92      0.92        89

# The True row is the expensive apartments: precision 0.69 and recall 0.75, as in Task 11.
# The False row is the other apartments, the same numbers seen from their side.
# support is how many of each class there are in the test data.
# f1-score combines precision and recall into one number. accuracy 0.92 looks good, but
# the True row tells you more.
# macro avg is the plain mean of the two rows. weighted avg counts each row by
# its support, so the 77 cheaper apartments pull it toward the False row.