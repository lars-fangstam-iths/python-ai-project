from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split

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

always_no = [False] * len(target_test)

# target = apartments["price"] > 6_000_000 makes the target True or False for each apartment,
# so the question is yes or no.
# accuracy_score(right, guessed) is the share of apartments the answers got right.
# recall_score(right, guessed) is the share of the really expensive apartments
# that the answers found.
# :.2f shows a decimal number with two decimals.
print(f"Accuracy: {accuracy_score(target_test, always_no):.2f}")
print("Expensive apartments in the test data:", target_test.sum())
print(f"Recall: {recall_score(target_test, always_no):.2f}")

# Guess: From task 14, the share over 6m was 5%.
# A model that never says yes would be right 95% of the time.

# Result:
# Accuracy: 0.93
# Expensive apartments in the test data: 6
# Recall: 0.00

# 93 percent right, and it finds none of the 6 expensive apartments.
# The share it finds is the recall: 0 of 6, or 0.00. An accuracy that sounds good says
# almost nothing when one class is rare.
