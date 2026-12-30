from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

PRACTICE = Path(__file__).parent.parent

# model = joblib.load(PRACTICE / "models" / "model.joblib")
@st.cache_resource
def load_model():
    return joblib.load(PRACTICE / "models" / "model.joblib")

model = load_model()

apts = pd.read_csv(PRACTICE / "data" / "apartments_clean.csv")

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
elevator = st.radio(
    "Elevator",
    ["Yes", "No", "Unknown"],
    index=2,
)

year_built = None
if st.checkbox("Year built is known"):
    year_built = st.number_input(
        "Year built",
        min_value=1900,
        max_value=2024,
        value=1965,
    )

apartment = pd.DataFrame({
    "living_area": [living_area],
    "rooms": [rooms],
    "year_built": [year_built],
    "monthly_fee": [None],
    "district": [district],
    "elevator": [elevator.lower()],
})
price = model.predict(apartment)[0]

st.metric("Predicted price", f"{price:,.0f} SEK")

st.caption("The model is wrong on average by 260.000 SEK.")

left, right = st.columns(2)
left.metric("Predicted price", f"{price:,.0f} SEK")
right.metric("Price per sqm", f"{price / living_area:,.0f} SEK")

same_district = apts["district"] == district
same_size = (apts["living_area"] - living_area).abs() <= 5

st.subheader("Similar apartments")
st.dataframe(apts[same_district & same_size])