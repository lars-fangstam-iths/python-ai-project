from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_csv(DATA / "apartments.csv")

apt_under_2m = apartments[apartments["price"] < 2000000]
print(len(apt_under_2m))