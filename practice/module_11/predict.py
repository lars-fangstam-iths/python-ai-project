import argparse
from pathlib import Path

import joblib
import pandas as pd

PRACTICE = Path(__file__).parent.parent
DISTRICTS = ["Angered", "Centrum", "Frölunda", "Linné", "Majorna", "Örgryte"]

parser = argparse.ArgumentParser(description="Predict the price of an apartment.")
parser.add_argument("--living-area", type=float, required=True)
parser.add_argument("--rooms", type=float, required=True)
parser.add_argument("--district", choices=DISTRICTS, required=True)
arguments = parser.parse_args()

if not 18 <= arguments.living_area <= 133:
    parser.error("--living-area must be between 18 and 133")

model = joblib.load(PRACTICE / "models" / "model.joblib")
apartment = pd.DataFrame({
    "living_area": [arguments.living_area],
    "rooms": [arguments.rooms],
    "year_built": [None],
    "monthly_fee": [None],
    "district": [arguments.district],
    "elevator": ["unknown"],
})
price = model.predict(apartment)[0]
print(f"Predicted price: {price:,.0f} SEK")