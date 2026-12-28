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
target = data["price"] > 5_000_000

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1, stratify=target
)

# The missing years and fees are filled in inside the pipeline, with medians from the training data.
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

print(confusion_matrix(target_test, predictions))

# [[73  4]
#  [ 3  9]]

# The first row is the apartments that are not over 5 million: 73 right, and 4 the model
# wrongly calls expensive.

# The second row is the 12 that are: the model misses 3, and finds 9.

# A baseline that always says no gets 77 of the 89 right: accuracy 0.87, and it finds none
# of the 12. So accuracy alone says little here, and the matrix says more.

# make_pipeline(SimpleImputer(...), StandardScaler()) is a small pipeline inside
# the ColumnTransformer. The number columns need two steps in order: fill in what is
# missing, then scale. The category columns need one.

# StandardScaler puts the numbers on the same scale, which logistic regression works best with.   