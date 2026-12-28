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

PROJECT = Path(__file__).parent.parent
print("PROJECT", PROJECT)

# data = pd.read_csv(PROJECT / "practice" / "data" / "apartments_clean.csv")
data = pd.read_csv(PROJECT / "practice" / "data" / "olympics_dataset_cleaned.csv")

print(data.head())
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

small_data = data.head()

# Aggregate data by athlete
athlete_medals = small_data.groupby("Name").agg({
    "Medal": lambda x: (x != "No medal").sum(),  # Count medals
    "NOC": "first",  # Country
    "Sport": lambda x: x.mode()[0] if not x.mode().empty else "Unknown",  # Most common sport
    "Year": ["min", "max", "count"],  # Years active, num competitions
}).reset_index()

# Flatten column names
athlete_medals.columns = ["Name", "medal_count", "NOC", "Sport", "year_min", "year_max", "num_events"]
athlete_medals["years_active"] = athlete_medals["year_max"] - athlete_medals["year_min"]

# Now you can predict medal_count using other features
target = athlete_medals["medal_count"]
features = athlete_medals[["Sport", "NOC", "years_active"]]  # Can't use Name directly in sklearn

numbers = ["Year", "player_id"]
categories = ["NOC", "City", "Sport"]
features = data[numbers + categories]

classification = False
if classification:
    target = data["price"] > 5_000_000
    scoring = "recall"
    candidates = {
        "baseline": DummyClassifier(strategy="most_frequent"),
        "logistic regression": LogisticRegression(max_iter=1000),
        "random forest": RandomForestClassifier(random_state=1),
    }
else:
    target = data["Year"]
    scoring = "neg_mean_absolute_error"
    candidates = {
        "baseline": DummyRegressor(strategy="median"),
        "linear regression": LinearRegression(),
        "random forest": RandomForestRegressor(random_state=1),
    }

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
    stratify=target if classification else None,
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
    if classification:
        print(f"{name}, mean recall:\n{means[name]:.2f}\n")
    else:
        print(f"{name}, mean MAE:\n{-means[name]:,.0f} SEK\n")

best = max(means, key=means.get)
print(f"Best model:\n{best}\n")
model = make_pipeline(preparation, candidates[best])
model.fit(features_train, target_train)
predictions = model.predict(features_test)
if classification:
    print(f"Confusion matrix:\n{confusion_matrix(target_test, predictions)}\n")
    print(f"Precision:\n{precision_score(target_test, predictions):.2f}\n")
    print(f"Recall:\n{recall_score(target_test, predictions):.2f}")
else:
    print(f"MAE:\n{mean_absolute_error(target_test, predictions):,.0f} SEK\n")
    rmse = mean_squared_error(target_test, predictions) ** 0.5
    print(f"RMSE:\n{rmse:,.0f} SEK\n")
    print(f"R²:\n{r2_score(target_test, predictions):.2f}")

# Classification = False:

# baseline, mean MAE:
# 1,279,455 SEK

# linear regression, mean MAE:
# 385,307 SEK

# random forest, mean MAE:
# 287,184 SEK

# Best model:
# random forest

# MAE:
# 264,584 SEK

# RMSE:
# 370,415 SEK

# R²:
# 0.94

# Classification = True (does it cost over 5m):

# baseline, mean recall:
# 0.00

# logistic regression, mean recall:
# 0.68

# random forest, mean recall:
# 0.76

# Best model:
# random forest

# Confusion matrix:
# [[71  6]
#  [ 2 10]]

# Precision:
# 0.62

# Recall:
# 0.83

# Removed this:
# # Aggregate data by athlete
# athlete_medals = data.groupby("Name").agg({
#     "Medal": lambda x: (x != "No medal").sum(),  # Count medals
#     "NOC": "first",  # Country
#     "Sport": lambda x: x.mode()[0] if not x.mode().empty else "Unknown",  # Most common sport
#     "Year": ["min", "max", "count"],  # Years active, num competitions
#     "Sex": "first",  # Add Sex column
# }).reset_index()

# # Flatten column names
# athlete_medals.columns = ["Name", "medal_count", "NOC", "Sport", "year_min", "year_max", "year_count", "Sex"]
# athlete_medals["years_active"] = athlete_medals["year_max"] - athlete_medals["year_min"]

# # Now you can predict medal_count using other features
# target = athlete_medals["medal_count"]
# features = athlete_medals[["Sport", "NOC", "Sex", "years_active"]]  # Can't use Name directly in sklearn
