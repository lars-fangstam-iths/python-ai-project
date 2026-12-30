from pathlib import Path
import json
import joblib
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

from country_codes import all_noc_codes

# Predict which sport an athlete competed in.
# We are using classification to predict the sport based on athlete features.

PROJECT = Path(__file__).parent.parent
DATA = Path(__file__).parent.parent / "practice/data"


# LOAD THE RAW DATA

raw = pd.read_csv(DATA / "olympics_dataset.csv")


# CLEAN THE DATA

raw = pd.read_csv(DATA / "olympics_dataset.csv")

print(raw.shape) # (252565, 11)

cleaned = raw.copy()
# Replace Team with country names from NOC codes:
cleaned["Team"] = cleaned["NOC"].map(all_noc_codes)
# If the NOC code did not exist in the list, Team will now be NaN. Remove those:
cleaned = cleaned.dropna(subset=["Team"])

invalid_team_names = raw[raw["Team"] != raw["NOC"].map(all_noc_codes)].copy()
print(len(invalid_team_names))

# Make sure all City names have their english names, for consistency.
# Only Athens and Moscow needs to be fixed.
cleaned["City"] = cleaned["City"].replace({
    "Athina": "Athens",
    "Moskva": "Moscow"
})

print(f"raw length: {len(raw)}")
print(f"cleaned length: {len(cleaned)}")
print(f"rows removed: {len(raw) - len(cleaned)}")

cleaned.to_csv(DATA / "olympics_dataset_cleaned.csv", index=False)


# CREATE NORDIC DATASET (SMALLER AND FASTER)

raw = pd.read_csv(DATA / "olympics_dataset_cleaned.csv")

# Filter for Nordic countries based on NOC codes
nordic_nocs = [code for code in all_noc_codes if code in ["DEN", "FIN", "ISL", "NOR", "SWE"]]
nordic_data = raw[raw["NOC"].isin(nordic_nocs)]

# Save the filtered dataset
nordic_data.to_csv(DATA / "olympics_dataset_nordic.csv", index=False)


# LOAD CLEANED DATASET

# Using only the Nordic countries dataset.
data = pd.read_csv(PROJECT / "practice" / "data" / "olympics_dataset_nordic.csv")
# data_full = pd.read_csv(PROJECT / "practice" / "data" / "olympics_dataset_cleaned.csv")


# REMOVE CLASSES WITH TOO FEW SAMPLES

# Remove classes with too few samples (need at least cv=5 for stratified cross-validation)
# Filter out sports with fewer than 5 samples
min_samples = 5
sport_counts = data["Sport"].value_counts()
sports_to_keep = sport_counts[sport_counts >= min_samples].index
print(f"\nRemoving sports with fewer than {min_samples} samples:")
removed_sports = sport_counts[sport_counts < min_samples]
for sport, count in removed_sports.items():
    print(f"  - {sport}: {count} sample(s)")



# MAKE FIGURES


# TRAIN, TEST, AND SAVE

numbers = ["Year"]
categories = ["NOC", "Sex", "Medal"]
features = data[numbers + categories]
target = data["Sport"]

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

best = max(means, key=means.get)
print(f"Best model:\n{best}\n")
model = make_pipeline(preparation, candidates[best])
model.fit(features_train, target_train)
predictions = model.predict(features_test)

print("\n" + "="*50)
print("MODEL COMPARISON SUMMARY")
print("="*50)
for name, score in sorted(means.items(), key=lambda x: x[1], reverse=True):
    marker = " ← BEST" if name == best else ""
    print(f"{name:20} | Accuracy: {score:.4f}{marker}")
print("="*50 + "\n")

best_accuracy = means[best]
print(f"✓ Selected best model: '{best}' (accuracy: {best_accuracy:.4f})")
model = make_pipeline(preparation, candidates[best])
model.fit(features_train, target_train)
predictions = model.predict(features_test)

print(f"Confusion matrix:\n{confusion_matrix(target_test, predictions)}\n")
precision = precision_score(target_test, predictions, average='weighted', zero_division=0)
recall = recall_score(target_test, predictions, average='weighted', zero_division=0)
print(f"Precision: {precision:.2f}\n")
print(f"Recall: {recall:.2f}\n")

models_dir = PROJECT / "models"
models_dir.mkdir(exist_ok=True)
model_path = models_dir / "model.joblib"
joblib.dump(model, model_path)

metadata_path = models_dir / "model_metadata.json"
metadata = {
    "model_name": best,
    "cross_val_accuracy": float(best_accuracy),
    "test_precision": float(precision),
    "test_recall": float(recall),
}
with open(metadata_path, "w") as f:
    json.dump(metadata, f, indent=2)

print(f"✓ Saved model: {model_path}")
print(f"✓ Saved metadata: {metadata_path}")
print("Saved models/model.joblib")