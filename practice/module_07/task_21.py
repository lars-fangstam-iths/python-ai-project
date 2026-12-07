from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

# Split data into training and test sets. They must not overlap.
# random_state=1, picke the same rows every time.
training_data = apartments.sample(frac=0.8, random_state=1)
test_data = apartments.drop(training_data.index)

print(f"Training data: {len(training_data)}")
print(f"Test data: {len(test_data)}")

# Find median from training data.
training_median = training_data["monthly_fee"].median()
test_median = test_data["monthly_fee"].median()
print(f"\nTraining median:\n{training_median}")
print(f"Test median:\n{test_median}")

# Fill both training data and test data with the median.
print(f"\nMissing training databefore fill: {training_data['monthly_fee'].isna().sum()}")
training_data["monthly_fee"] = training_data["monthly_fee"].fillna(training_median)
print(f"Missing training data after fill: {training_data['monthly_fee'].isna().sum()}")

print(f"\nMissing test data before fill: {test_data['monthly_fee'].isna().sum()}")
test_data["monthly_fee"] = test_data["monthly_fee"].fillna(training_median)
print(f"Missing test data after fill: {test_data['monthly_fee'].isna().sum()}")