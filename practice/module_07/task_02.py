from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apts_raw = pd.read_csv(DATA / "apartments_raw.csv")

print(apts_raw.info()) # rooms is a str
