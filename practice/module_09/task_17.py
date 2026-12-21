from pathlib import Path
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
import joblib

PRACTICE = Path(__file__).parent.parent
MODELS = Path(__file__).parent.parent / "models"

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

apts = apts.dropna(subset=["monthly_fee"])

features = pd.get_dummies(
    apts[["living_area", "monthly_fee", "district"]],
    columns=["district"],
    dtype=int,
)
target = apts["price"]

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
)

model = KNeighborsRegressor()
standardscaler = StandardScaler()

pipeline = make_pipeline(standardscaler, model)

pipeline.fit(features_train, target_train)
predictions = pipeline.predict(features_test)

baseline = [target_train.median()] * len(target_test)
test_mae = mean_absolute_error(target_test, predictions)

print(f"Baseline MAE: {mean_absolute_error(target_test, baseline):,.0f} SEK")
print(f"K-NN MAE, scaled: {test_mae:,.0f} SEK")

# Baseline MAE: 1,175,824 SEK
# K-NN MAE, scaled: 349,405 SEK

# StandardScaler puts every feature on a similar scale, so the fee’s large numbers
# no longer decide the distances alone. The pipeline scales with the values it
# learned from the training data, both when it trains and when it predicts.

joblib.dump(pipeline, MODELS / "knn_pipeline.pkl")

loaded = joblib.load(MODELS / "knn_pipeline.pkl")

print(f"Loaded model:\n{loaded}")
# Pipeline(steps=[('standardscaler', StandardScaler()),
# ('kneighborsregressor', KNeighborsRegressor())])

print(f"\nColumns:\n{features.columns.tolist()}")
# ['living_area', 'monthly_fee', 'district_Angered', 'district_Centrum', 'district_Frölunda',
# 'district_Linné', 'district_Majorna', 'district_Örgryte']

# The pipeline is saved with its two steps, the scaler and k-NN.
# The district columns are made before the pipeline, with get_dummies,
# so they are not part of it: whoever uses the model must give it the same eight columns,
# in the same order. 