from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

PRACTICE = Path(__file__).parent.parent
apartments = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

numbers = ["living_area", "rooms"]
categories = ["district"]
preparation = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), numbers),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])
model = make_pipeline(preparation, LinearRegression())
model.fit(apartments[numbers + categories], apartments["price"])

# ValueError: Found unknown categories ['Hisingen'] in column 0 during transform
transformed_data = model.named_steps['columntransformer'].transform(apartments[numbers + categories])
feature_names = model.named_steps['columntransformer'].get_feature_names_out()
print(feature_names)
# There is no district called Hisingen.
# ['numbers__living_area' 'numbers__rooms' 'categories__district_Angered'
#  'categories__district_Centrum' 'categories__district_Frölunda'
#  'categories__district_Linné' 'categories__district_Majorna'
#  'categories__district_Örgryte']
# Solution: OneHotEncoder(handle_unknown="ignore")
# The encoder gives an unknown district 0 in every district column, and goes on
# It predicts, but with care: the model knows nothing about Hisingen, so it predicts as if
# the district were none of the six. A real project would say so, or refuse.

# ValueError: columns are missing: {'rooms'}
# Add "rooms" to the DataFrame:
new_apartment = pd.DataFrame({"living_area": [70], "rooms": [3], "district": ["Hisingen"]})
print(f"Predicted price: {model.predict(new_apartment)[0]:,.0f} SEK")