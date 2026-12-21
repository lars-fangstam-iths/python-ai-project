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

# Create the model:
model = LinearRegression()
# Train the model. Let it learn from the training examples:
model.fit(features_train, target_train)
# The new apartment is a DataFrame with the same columns as the features the model trained on.
three_room_apartment = pd.DataFrame({"living_area": [70], "rooms": [3]})
# predict returns a NumPy array of predictions, one for each row you give it, and [0] is the first.
predictions = model.predict(three_room_apartment)

print(f"Guess for three room apartment: {predictions[0]:,.0f} SEK")
# 3,397,671 SEK.


