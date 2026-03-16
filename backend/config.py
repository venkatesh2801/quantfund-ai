import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
ML_DIR = os.path.join(BASE_DIR, "ml")
DB_PATH = os.path.join(BASE_DIR, "quantfund.db")
CSV_PATH = os.path.join(DATA_DIR, "mutual_funds.csv")
MODEL_PATH = os.path.join(ML_DIR, "model.pkl")

RISK_FREE_RATE = 0.02
TRADING_DAYS_PER_YEAR = 252
