from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

features = pd.get_dummies(
    apts[["living_area", "rooms", "district"]],
    columns=["district"],
    dtype=int,
)
target = apts["price"] > 6_000_000

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = LogisticRegression(max_iter=1000)
model.fit(features_train, target_train)
predictions = model.predict(features_test)
print(f"Accuracy: {accuracy_score(target_test, predictions):.2f}")
print("Expensive apartments in the test data:", target_test.sum())
print("Found:", (predictions & target_test).sum())
print(f"Recall: {recall_score(target_test, predictions):.2f}")

# predictions & target_test is True where both say “expensive”.

# Result:
# Accuracy: 0.96
# Expensive apartments in the test data: 6
# Found: 2
# Recall: 0.33 (found 2 of 6)