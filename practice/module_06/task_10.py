from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

apt_under_3m = apartments[
    (apartments["district"] == "Majorna") & (apartments["price"] < 3000000)
]
print(len(apt_under_3m))
print(apt_under_3m.head())