from pathlib import Path
import pandas as pd

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

# Features:
# living_area = apts["living_area"]
# rooms = apts["rooms"]
# Target:
# price = apts["price"]

features = apts[["living_area", "rooms"]]
target = apts["price"]

print("Features:", features.shape)
print("Living area:", features["living_area"].shape)
print("Rooms:", features["rooms"].shape)
print("Target:", target.shape)
print("First three rows of features: ", features.head(3))

# Features: (443, 2)
# Living area: (443,)
# Rooms: (443,)
# Target: (443,)

# First three rows of features:     living_area  rooms
# 0         74.0    3.0
# 1         97.0    4.0
# 2         38.0    1.0

# The features are a DataFrame with two columns. The target is one column, a Series: 443 values.
# Its shape, (443,), is a tuple with one number, because a Series has no columns.
# The comma shows that it is a tuple.