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
target = data["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

preparation = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numbers),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])

model = make_pipeline(preparation, RandomForestRegressor(max_depth=8, random_state=1))

model.fit(features_train, target_train)

names = model[0].get_feature_names_out()
importances = pd.Series(model[-1].feature_importances_, index=names)
importances = importances.sort_values(ascending=False)
print(importances.head(6).round(3))

# numbers__living_area             0.591
# categories__district_Angered     0.189
# categories__district_Frölunda    0.090
# categories__district_Centrum     0.065
# numbers__monthly_fee             0.020
# numbers__year_built              0.012
# dtype: float64

# The living area matters most, then whether the apartment is in
# Angered, Frölunda or Centrum.

# The fee matters little here, although it surely relates to the price. In this data the fee and the living area move closely together (a correlation of 0.91, where 1 would be a perfect match), so the forest gets much of the same information from the living area.

# model[0] is the pipeline’s first step, the preparation, and model[-1] the last, the forest.

# get_feature_names_out() asks the preparation for the names of the columns it made, one-hot columns included.

# feature_importances_ measures how much the splits on each column reduced squared error in the trees during training. The values are scaled to add up to 1.

# pd.Series(values, index=names) puts each importance beside its column’s name, so they can be sorted together.

# numbers__ and categories__ before each name are the ColumnTransformer’s step names, then two underscores, then the column.
