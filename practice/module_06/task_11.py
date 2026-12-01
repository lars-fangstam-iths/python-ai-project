from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

# selected_apts = apartments[
#     (apartments["district"] == "Centrum") | (apartments["district"] == "Linné")
# ]
selected_apts = apartments[apartments["district"].isin(["Centrum", "Linné"])]

print(len(selected_apts))
print(selected_apts.head())
