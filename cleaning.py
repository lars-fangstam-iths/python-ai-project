from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "practice/data"

medalists = pd.read_csv(DATA / "olympics_dataset.csv")

# The dataset is called: Summer Olympics Medals (1896-2024)
# but it includes all athlietes, not only medalists.

# 252565 rows, 11 columns
# print(f"Rows and columns:\n{medalists.shape}")
# print(f"Head:\n{medalists.head()}")
# print(f"Tail:\n{medalists.tail()}")

# Info
# There are 252565 rows, every column has 252565 Non-Null values,
# so there are no null values is any column.
# print(f"Info:\n{medalists.info()}")

# Missing values
# All columns have 0 missing values.
# print(f"\nMissing values:\n{medalists.isna().sum()}")

# Describe
# The lowest player_id is 0, which is unusual.
# Year: min is 1896, and max is 2024, looks correct.
# A player_id can be in the dataset multiple times, if multiple participations.

# !!! Some team names: "Satchmo", "Mainz", "Solos Carex", "Dow Jones", "Digby"
# Should be a country, I need to go through them and clear out those.

# !!! NOC codes:
# "UNK" (likely "unknown" - remove these)
# "NFL" (football league? check the context in the dataset)
# "YMD", "TUV", "NBO" (don't correspond to valid ISO 3166-1 alpha-3 codes)
# TUV should be correct? Check and fix if necessary.

# !!! City names:
# "Athina" instead of "Athens"
# "Moskva" instead of "Moscow"
# Make naming consistent.

# 84.6% of records have "No medal".
# List includes more than medalists, ok for now, unless we want only medalists.

# Same player_id multiple times, make sure athlete has the same name, so it is the same person.

# (??? too much ???) If a /event/etc name is in the dataset multiple times, make spelling consistent.

print(f"\nDescribe:\n{medalists.describe()}")

# Value counts
# print(f"\nValue counts:\n{medalists.value_counts()}")

# How many medalists have missing values?
# dropna only catches NaN/None values.
without_missing_value = medalists.dropna()
# print(f"Medalists with no missing values:\n{len(without_missing_value)}")
# print(f"Medalists with missing values:\n{len(medalists) - len(without_missing_value)}")
# missing_value = medalists.dropna(subset=["living_area", "price"])

# Categories:
# player_id: Unique identifier for each athlete.
# Name: Name of the athlete.
# Sex: Gender of the athlete (Male (M) / Female (F)).
# Team: Country the athlete represented (ex. Sweden).
# NOC: National Olympic Committee code for the country (ex. SWE).
# Year: Year of the Olympic Games.
# Season: Season of the Olympic Games (Summer).
# City: Host city of the Olympic Games.
# Sport: Sport category in which the athlete competed (ex. Athletics).
# Event: Specific event within the sport (ex. Women's 100m).
# Medal: Type of medal awarded (Gold, Silver, Bronze) or "No medal" if not awarded.

for col in medalists.columns:
    print(f"\n{col}:")
    print(medalists[col].value_counts(dropna=False))