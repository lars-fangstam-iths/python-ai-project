from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

PRACTICE = Path(__file__).parent.parent
model = joblib.load(PRACTICE / "models" / "model.joblib")

st.title("What sport did someone compete in?")

year = st.slider(
    "Olympic year",
    min_value=1896,
    max_value=2024,
    value=2000,
)

country = st.selectbox(
    "Athlete country",
    ["DEN", "FIN", "ISL", "NOR", "SWE"],
)

sex = st.selectbox(
    "Athlete sex",
    ["M", "F"],
)

medal = st.selectbox(
    "Medal won",
    ["Gold", "Silver", "Bronze"],
)

sport = pd.DataFrame({
    "Year": [year],
    "Sex": [sex],
    "NOC": [country],
    "Medal": [medal],
})

sport = model.predict(sport)[0]

st.metric("Predicted sport", f"{sport}")