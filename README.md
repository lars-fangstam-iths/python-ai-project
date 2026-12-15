# My machine learning project

My machine learning project for the course.

Something with olympic athletes. Not really decided yet but the dataset looks interesting.

## Dataset and License

This project uses the Summer Olympics Medals (1896–2024) dataset.

The dataset is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** license.

Creator: Stefany De Oliveira

Original dataset: https://www.kaggle.com/datasets/stefanydeoliveira/summer-olympics-medals-1896-2024

License: https://creativecommons.org/licenses/by-nc-sa/4.0/

The dataset may have been modified or processed for analysis as part of this project.

This project is intended for educational and non-commercial purposes.

## Categories in the Dataset
player_id: Unique identifier for each athlete.
Name: Name of the athlete.
Sex: Gender of the athlete (Male (M) / Female (F)).
Team: Country the athlete represented (ex. Sweden).
NOC: National Olympic Committee code for the country (ex. SWE).
Year: Year of the Olympic Games.
Season: Season of the Olympic Games (Summer).
City: Host city of the Olympic Games.
Sport: Sport category in which the athlete competed (ex. Athletics).
Event: Specific event within the sport (ex. Women's 100m).
Medal: Type of medal awarded (Gold, Silver, Bronze) or "No medal" if not awarded.

## Cleaning the Dataset

### Looked for problems but seems fine

There are 252565 rows, every column has 252565 Non-Null values, so there are no null values is any column.
print(f"Info:\n{raw.info()}")

All columns have 0 missing values.
print(f"\nMissing values:\n{raw.isna().sum()}")

Year: min is 1896, and max is 2024, looks correct.
print(f"Info:\n{raw.describe()}")

### Found problems

| Problem | Decision | Why |
|---|---|---|
| Each athlete has a Team name that should be a country name (ex. Sweden). They also have an NOC code (ex. SWE). Many Team names are not real countries but looks like local team names, like "Swedish Star" or "Sydney Rowing Club". Some have suffixes like "Malaysia-1" and "Malaysia-2". There are 252565 rows. 9527 have a Team name that does not Match the NOC code. | Create a list of NOC codes and matching country name (scripts/country_codes.py). Replace all Team names with the country name gotten from that list. | I want to use the data to look at athletes and countries. A team name like "Sydney Rowing Club" is not really interesting. There are 1193 unique Team names before cleaning. Better with 226 country names and not a lot of nonsense.

| Problem | Decision | Why |
|---|---|---|
| Moscow and Athens are written as Moskva and Athina. | Replace Athina with Athens and Moskva with Moscow. | I want all City names to have their english spelling, for consistency. 

Template:
| Problem | Decision | Why |
|---|---|---|
| <what you found, and how many rows> | <what you did> | <why that is right for this data> |
| <the next problem> | <what you did> | <why> |
