import joblib
import pandas as pd
from .config import *
from .data_loader import load_data
from .preprocessing import preprocess

def forecast_prophet():
    model = joblib.load(PROPHET_MODEL_PATH)
    future = model.make_future_dataframe(periods=FORECAST_PERIODS, freq='M')
    forecast = model.predict(future)
    return forecast[['ds','yhat']]