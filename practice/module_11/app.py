from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

PRACTICE = Path(__file__).parent.parent
model = joblib.load(PRACTICE / "models" / "model.joblib")

st.title("What does an apartment cost?")

living_area = st.slider(
    "Living area (m²)",
    min_value=18,
    max_value=133,
    value=68,
)
rooms = st.slider(
    "Rooms",
    min_value=1.0,
    max_value=5.0,
    value=3.0,
    step=0.5,
)
district = st.selectbox(
    "District",
    ["Angered", "Centrum", "Frölunda", "Linné", "Majorna", "Örgryte"],
)

apartment = pd.DataFrame({
    "living_area": [living_area],
    "rooms": [rooms],
    "year_built": [None],
    "monthly_fee": [None],
    "district": [district],
    "elevator": ["unknown"],
})
price = model.predict(apartment)[0]

st.metric("Predicted price", f"{price:,.0f} SEK")