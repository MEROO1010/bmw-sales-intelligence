import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW_DATA_PATH = os.path.join(BASE_DIR, "data/raw/bmw_sales.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data/processed/processed_sales.csv")

PROPHET_MODEL_PATH = os.path.join(BASE_DIR, "models/prophet_model.pkl")
XGB_MODEL_PATH = os.path.join(BASE_DIR, "models/xgboost_model.pkl")

FORECAST_PERIODS = 24