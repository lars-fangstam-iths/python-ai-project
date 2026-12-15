from pathlib import Path
import pandas as pd
from scripts.country_codes import all_noc_codes

DATA = Path(__file__).parent / "practice/data"

raw = pd.read_csv(DATA / "olympics_dataset.csv")

print(raw.shape) # (252565, 11)

cleaned = raw.copy()
# Replace Team with country names from NOC codes:
cleaned["Team"] = cleaned["NOC"].map(all_noc_codes)
# If the NOC code did not exist in the list, Team will now be NaN. Remove those:
cleaned = cleaned.dropna(subset=["Team"])

invalid_team_names = raw[raw["Team"] != raw["NOC"].map(all_noc_codes)].copy()
print(len(invalid_team_names))

# Make sure all City names have their english names, for consistency.
# Only Athens and Moscow needs to be fixed.
cleaned["City"] = cleaned["City"].replace({
    "Athina": "Athens",
    "Moskva": "Moscow"
})

print(f"raw length: {len(raw)}")
print(f"cleaned length: {len(cleaned)}")
print(f"rows removed: {len(raw) - len(cleaned)}")

cleaned.to_csv(DATA / "olympics_dataset_cleaned.csv", index=False)
