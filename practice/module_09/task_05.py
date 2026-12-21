from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

features = apts[["living_area", "rooms"]]
target = apts["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

# All coming models must be closer than the baseline (1.2 million SEK off).
guess = [target_train.median()] * len(target_test)
mae = mean_absolute_error(target_test, guess)

# Create the model:
model = LinearRegression()
# Train the model. Let it learn from the training examples:
model.fit(features_train, target_train)
# Give it features it has not seen, and it answers with a price for each row:
predictions = model.predict(features_test)

mae = mean_absolute_error(target_test, predictions)
print(f"Mean absolute error: {mae:,.0f} SEK")
# 887,952 SEK, closer than the baseline.


