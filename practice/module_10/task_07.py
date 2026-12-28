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

# search.predict uses the best model, retrained on all the training data.
predictions = search.predict(features_test)

print(f"MAE: {mean_absolute_error(target_test, predictions):,.0f} SEK")
# MAE: 260,548 SEK
