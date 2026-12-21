from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

PRACTICE = Path(__file__).parent.parent
apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

features = pd.get_dummies(
    apts[["living_area", "rooms", "district"]],
    columns=["district"],
    dtype=int,
)
target = apts["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = RandomForestRegressor(random_state=1)
# model.fit(features_train, target_train)
# training_mae = mean_absolute_error(target_train, model.predict(features_train))
# testing_mae = mean_absolute_error(target_test, model.predict(features_test))

scores = cross_val_score(
    LinearRegression(),
    features_train,
    target_train,
    cv=5,
    scoring="neg_mean_absolute_error",
)

scores_forest = cross_val_score(
    RandomForestRegressor(random_state=1),
    features_train,
    target_train,
    cv=5,
    scoring="neg_mean_absolute_error",
)

print(f"scores:\n{scores}")
# [-426191.29487633 -366566.95371056 -348761.13700896 -386131.78434385 -383959.61010104]
print(f"scores_forest:\n{scores_forest}")
# [-315482.19919517 -252335.65750056 -280508.8175721  -307141.12810194 -261414.50544218]

print(f"\nscores: {-scores.mean():,.0f} SEK")
print(f"scores_forest: {-scores_forest.mean():,.0f} SEK")
# scores: 382,322 SEK
# scores_forest: 283,376 SEK

# The first result is the five MAEs, rounded. They print with a point and no decimals,
# 426191., because they are decimal numbers with the decimals rounded away.
# Five measurements, between 348,761 and 426,191, instead of one. The mean is more
# to trust than a single split.
# scoring="neg_mean_absolute_error" gives the MAE as a negative number: scikit-learn
# always treats a higher score as better. -scores turns it back.
# The forest wins here too: 283,376 against 382,322, with the test data never used.
# So the forest is the model to take to the test data, once, at the end.
# Task 10 already showed its test number, 283,333.
# The test data is not used. It is kept for the end.
