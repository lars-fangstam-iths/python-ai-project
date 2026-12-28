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

# Predict which sport an athlete competed in.
# We are using classification to predict the sport based on athlete features.

PROJECT = Path(__file__).parent.parent
print("PROJECT", PROJECT)

# Can use only nordic countries since it is much smaller, so not so slow.
# data_full = pd.read_csv(PROJECT / "practice" / "data" / "olympics_dataset_cleaned.csv")
data = pd.read_csv(PROJECT / "practice" / "data" / "olympics_dataset_nordic.csv")
# print(data_full.shape)
# print(data.shape)
# (252247, 11)
# (17124, 11)

# print(data.head())
#    player_id                   Name Sex         Team  NOC  Year  Season         City       Sport                         Event     Medal
# 0          0              A Dijiang   M        China  CHN  1992  Summer    Barcelona  Basketball   Basketball Men's Basketball  No medal
# 1          1               A Lamusi   M        China  CHN  2012  Summer       London        Judo  Judo Men's Extra-Lightweight  No medal
# 2          2            Gunnar Aaby   M      Denmark  DEN  1920  Summer    Antwerpen    Football       Football Men's Football  No medal
# 3          3            Edgar Aabye   M      Denmark  DEN  1900  Summer        Paris  Tug-Of-War   Tug-Of-War Men's Tug-Of-War      Gold
# 4         26  Cornelia (-strannood)   F  Netherlands  NED  1932  Summer  Los Angeles   Athletics  Athletics Women's 100 metres  No medal

# Columns:
# - player_id: Unique player identifier
# - Name: Athlete's name
# - Sex: M/F
# - Team: Country/Team name
# - NOC: National Olympic Committee code
# - Year: Olympics year
# - Season: Summer/Winter
# - City: Host city
# - Sport: Sport type (Basketball, Judo, Football, etc.)
# - Event: Specific event
# - Medal: Target column (Gold, Silver, Bronze, No medal)

# For testing, using a small amount of data:
#small_data = data.head()

numbers = ["Year"]
categories = ["NOC", "Sex", "Medal"]
features = data[numbers + categories]
target = data["Sport"]

# Remove classes with too few samples (need at least cv=5 for stratified cross-validation)
# Filter out sports with fewer than 5 samples
min_samples = 5
sport_counts = data["Sport"].value_counts()
sports_to_keep = sport_counts[sport_counts >= min_samples].index
print(f"\nRemoving sports with fewer than {min_samples} samples:")
removed_sports = sport_counts[sport_counts < min_samples]
for sport, count in removed_sports.items():
    print(f"  - {sport}: {count} sample(s)")

# Removed sports:
# - Roque: 4 sample(s)
# - Alpinism: 4 sample(s)
# - Cycling Road, Cycling Mountain Bike: 4 sample(s)
# - Basque Pelota: 2 sample(s)
# - Cycling Road, Triathlon: 2 sample(s)
# - Aeronautics: 1 sample(s)
# - 3x3 Basketball, Basketball: 1 sample(s)

data = data[data["Sport"].isin(sports_to_keep)]
features = data[numbers + categories]
print(f"\nDataset shape after filtering: {data.shape}\n")
# Dataset shape after filtering: (252229, 11), or (17109, 11) with nordic dataset.

target = data["Sport"]
scoring = "accuracy"
# Use three classification approaches:
candidates = {
    "baseline": DummyClassifier(strategy="most_frequent"),
    "logistic regression": LogisticRegression(max_iter=1000),
    "random forest": RandomForestClassifier(random_state=1),
}

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
    stratify=target,
)
preparation = ColumnTransformer([
    (
        "numbers",
        make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
        numbers,
    ),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])

means = {}
for name, estimator in candidates.items():
    model = make_pipeline(preparation, estimator)
    scores = cross_val_score(
        model, features_train, target_train, cv=5, scoring=scoring
    )
    means[name] = scores.mean()
    print(f"{name}, mean accuracy: {means[name]:.2f}\n")

# For nordic dataset (accuracy, 0.33 = 33%):
# baseline, mean accuracy: 0.16
# logistic regression, mean accuracy: 0.23
# random forest, mean accuracy: 0.33

# The scores (0.16, 0.23, 0.33) are quite low because this is a multi-class
# classification problem predicting which sport an athlete competed in.
# Looking at the data, there are many different sports.

best = max(means, key=means.get)
print(f"Best model:\n{best}\n")
model = make_pipeline(preparation, candidates[best])
model.fit(features_train, target_train)
predictions = model.predict(features_test)

print(f"Confusion matrix:\n{confusion_matrix(target_test, predictions)}\n")
print(f"Precision:\n{precision_score(target_test, predictions, average='weighted', zero_division=0):.2f}\n")
print(f"Recall:\n{recall_score(target_test, predictions, average='weighted', zero_division=0):.2f}")
# Precision: 0.32
# Recall: 0.33
# The model is performing poorly, but in a consistent way.
# 32% of the predictions are correct, which aligns with the overall accuracy of the model.
# Of all the actual sports in the test set, the model only correctly
# identified 33% of them