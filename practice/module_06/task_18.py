from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"

apartments = pd.read_json(DATA / "apartments.json")

print(len(apartments))
print(apartments.head(3))
