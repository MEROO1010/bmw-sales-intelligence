import joblib
import xgboost as xgb
from prophet import Prophet
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from .config import *
from .data_loader import load_data
from .preprocessing import preprocess
from .feature_engineering import create_features

def train_prophet(df):
    prophet_df = df[['date','sales']].rename(columns={'date':'ds','sales':'y'})
    model = Prophet()
    model.fit(prophet_df)
    joblib.dump(model, PROPHET_MODEL_PATH)
    return model

def train_xgboost(df):
    df = create_features(df).dropna()

    X = df.drop(columns=['sales','date'])
    y = df['sales']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, shuffle=False, test_size=0.2
    )

    model = xgb.XGBRegressor(
        n_estimators=500,
        learning_rate=0.05,
        max_depth=5
    )

    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    print("XGBoost MAE:", mean_absolute_error(y_test, preds))

    joblib.dump(model, XGB_MODEL_PATH)
    return model

def run_training():
    df = load_data()
    df = preprocess(df)
    train_prophet(df)
    train_xgboost(df)

if __name__ == "__main__":
    run_training()