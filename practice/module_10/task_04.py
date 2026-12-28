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

# MEAN ABSOLUTE ERROR (MAE):
# Average of absolute differences between actual and predicted values.
# Formula: MAE = (1/n) * Σ|actual - predicted|
# - Measures average prediction error in original units (SEK in this case)
# - Easier to interpret than MSE (not squared)
# - Less sensitive to outliers than MSE
test_mean_absolute = mean_absolute_error(target_test, predictions)

# MEAN SQUARED ERROR (MSE):
# Average of squared differences between actual and predicted values.
# Formula: MSE = (1/n) * Σ(actual - predicted)²
# - Penalizes large errors more heavily due to squaring
# - More sensitive to outliers than MAE
# - To get back to original units, take the square root (RMSE)
test_mean_squared = mean_squared_error(target_test, predictions)

# R² SCORE (Coefficient of Determination):
# Measures how well the model explains variance in the target variable.
# Formula: R² = 1 - (SS_res / SS_tot)
# where SS_res = Σ(actual - predicted)² and SS_tot = Σ(actual - mean)²
# - Ranges from 0 to 1 (can be negative if model is worse than predicting mean)
# - R² = 1: Perfect fit (model explains 100% of variance)
# - R² = 0: Model is no better than predicting the mean value
# - Useful for comparing different models on the same data
test_r2 = r2_score(target_test, predictions)

# Print the evaluation metrics with formatted output
print(f"Random forest MAE:\n{test_mean_absolute:,.0f} SEK\n")
# RMSE (Root Mean Squared Error): Convert MSE back to original units for interpretation
print(f"Random forest RMSE:\n{test_mean_squared ** 0.5:,.0f} SEK\n")
# R² score: Higher values (closer to 1) indicate a better model fit
print(f"Random forest R²:\n{test_r2:,.2f}\n")
