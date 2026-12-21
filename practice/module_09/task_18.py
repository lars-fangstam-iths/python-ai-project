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

MODELS = Path(__file__).parent.parent / "models"

model = joblib.load(MODELS / "knn_pipeline.pkl")

apartment_to_predict = pd.DataFrame({
    "living_area": [70],
    "monthly_fee": [3500],
    "district_Angered": [0],
    "district_Centrum": [0],
    "district_Frölunda": [0],
    "district_Linné": [0],
    "district_Majorna": [1],
    "district_Örgryte": [0],
})

apartment_to_predict_2 = pd.DataFrame({
    "living_area": [50],
    "monthly_fee": [3000],
    "district_Angered": [0],
    "district_Centrum": [0],
    "district_Frölunda": [1],
    "district_Linné": [0],
    "district_Majorna": [0],
    "district_Örgryte": [0],
})

prediction = model.predict(apartment_to_predict_2)

print(f"Predicted price: {prediction[0]:,.0f} SEK")
# Apartment 1: Predicted price: 3,616,600 SEK
# Apartment 2: Predicted price: 1,734,200 SEK
