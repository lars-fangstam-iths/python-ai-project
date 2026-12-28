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
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PROJECT = Path(__file__).parent.parent.parent
PRACTICE = Path(__file__).parent.parent

data = pd.read_csv(PROJECT / "practice" / "data" / "apartments_clean.csv")
apts = data.copy()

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

# Build the full pipeline: data preparation + RandomForestRegressor
model = make_pipeline(preparation, RandomForestRegressor(random_state=1))

# Train the model on the training set
model.fit(features_train, target_train)

# Make predictions on the test set
predictions = model.predict(features_test)

fig, ax = plt.subplots()
ax.scatter(
    target_test / 1_000_000,
    predictions / 1_000_000,
    alpha=0.6,
)
ax.plot([0, 8], [0, 8], color="gray")
ax.set_title("Predicted vs Real prices")
ax.set_xlabel("Real price (million SEK)")
ax.set_ylabel("Predicted price (million SEK)")

fig.savefig(PRACTICE / "figures" / "module_10_task_05.png", bbox_inches="tight")
print("Saved practice/figures/module_10_task_05.png")

# ax.plot([0, 8], [0, 8], color="gray") draws a line from
# the point (0, 0) to (8, 8): where the predicted price equals the real one.
# Points on the gray line are perfect predictions. The points spread more for
# the expensive apartments, and most of the ones over 5 million fall below
# the line: the model predicts too low for them. That is where the large
# misses are, which is why the RMSE is larger than the MAE.
