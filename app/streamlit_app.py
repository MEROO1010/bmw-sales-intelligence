import streamlit as st
import pandas as pd
import joblib
from src.data_loader import load_data
from src.preprocessing import preprocess
from src.forecast import forecast_prophet

st.title("🚗 BMW Sales Intelligence Dashboard")

df = load_data()
df = preprocess(df)

st.subheader("Historical Sales")
st.line_chart(df.set_index('date')['sales'])

if st.button("Generate Forecast"):
    forecast = forecast_prophet()
    st.subheader("24-Month Forecast")
    st.line_chart(forecast.set_index('ds')['yhat'])