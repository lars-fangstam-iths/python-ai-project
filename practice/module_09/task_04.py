from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

features = apts[["living_area", "rooms"]]
target = apts["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

# [target_train.median()] * len(target_test) makes a list with the same guess repeated,
# one for each apartment in the test data. [0] * 3 is [0, 0, 0].

# mean_absolute_error(right, guessed) compares the two, apartment by apartment,
# and gives the average miss.

print(f"Median price in training set: {target_train.median():,.2f} SEK")

guess = [target_train.median()] * len(target_test)
mae = mean_absolute_error(target_test, guess)

print(f"Mean absolute error on test set: {mae:,.2f} SEK")

# All coming models must be closer than this baseline (1.2 million SEK off).

# Median price in training set: 3,003,500.00 SEK
# Mean absolute error on test set: 1,228,365.17 SEK

