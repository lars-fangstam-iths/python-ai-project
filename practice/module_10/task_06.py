from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split, GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PROJECT = Path(__file__).parent.parent.parent
PRACTICE = Path(__file__).parent.parent

data = pd.read_csv(PROJECT / "practice" / "data" / "apartments_clean.csv")
apts = data.copy()

numbers = ["living_area", "rooms", "year_built", "monthly_fee"]
categories = ["district", "elevator"]
features = data[numbers + categories]
target = data["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

preparation = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numbers),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])

model = make_pipeline(preparation, RandomForestRegressor(random_state=1))
# min_samples_leaf is the smallest number of apartments that a final answer
# at the bottom of a tree may rest on. With 5, a tree cannot end in an answer
# based on one apartment.
settings = {
    "randomforestregressor__max_depth": [4, 8, None],
    "randomforestregressor__min_samples_leaf": [1, 5],
}

search = GridSearchCV(model, settings, cv=5, scoring="neg_mean_absolute_error")
search.fit(features_train, target_train)

best_mae = -search.best_score_

# Six combinations with five folds each give 30 fits, then one final fit on all
# the training data with the best settings.

# search.best_params_ and search.best_score_ are what the search found.
# In scikit-learn, a name that ends with _ is something learned when fit ran.

print(f"Best settings:\n{search.best_params_}")
print(f"\nBest mean MAE in cross-validation:\n{best_mae:,.0f} SEK")

# Best settings:
# {'randomforestregressor__max_depth': 8, 'randomforestregressor__min_samples_leaf': 1}

# Best mean MAE in cross-validation:
# 286,420 SEK


# First attempt:

# model = make_pipeline(preparation, GridSearchCV(
#     RandomForestRegressor(random_state=1),
#     param_grid={
#         "max_depth": [4, 8],
#         "min_samples_leaf": [1, 5],
#     },
#     cv=5,
# ))

# model.fit(features_train, target_train)

# print(f"Best params: {model.named_steps['gridsearchcv'].best_params_}")
# print(f"Best score: {-model.named_steps['gridsearchcv'].best_score_}")

# # Best params: {'max_depth': 8, 'min_samples_leaf': 1}
# # Best score: -0.9364440309816023
