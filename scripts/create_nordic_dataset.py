from pathlib import Path
import pandas as pd
from country_codes import all_noc_codes

DATA = Path(__file__).parent.parent / "practice/data"
print("DATA", DATA)

raw = pd.read_csv(DATA / "olympics_dataset_cleaned.csv")

# Filter for Nordic countries based on NOC codes
nordic_nocs = [code for code in all_noc_codes if code in ["DEN", "FIN", "ISL", "NOR", "SWE"]]
nordic_data = raw[raw["NOC"].isin(nordic_nocs)]

# Save the filtered dataset
nordic_data.to_csv(DATA / "olympics_dataset_nordic.csv", index=False)