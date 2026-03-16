import os
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from services.analytics import load_all_data, get_available_funds, get_all_metrics
from config import MODEL_PATH, ML_DIR


def _assign_label(risk_score: float) -> str:
    """Assign risk category based on score thresholds."""
    if risk_score < 0.4:
        return "low"
    elif risk_score <= 0.65:
        return "moderate"
    else:
        return "high"


def _build_training_data():
    """
    Build training set by computing metrics over rolling windows
    (full, 4-year, 3-year, 2-year, 1-year) for each fund to augment data.
    """
    import pandas as pd
    from services.analytics import (
        calculate_daily_returns, calculate_volatility,
        calculate_sharpe_ratio, calculate_max_drawdown,
        calculate_cagr, calculate_risk_score
    )

    df_all = load_all_data()
    funds = get_available_funds()
    windows = [None, 48, 36, 24, 12]  # None = full data, others = months

    features = []
    labels = []

    for fund in funds:
        fund_df = df_all[df_all["fund_name"] == fund].sort_values("date").reset_index(drop=True)
        total_months = len(fund_df)

        for window in windows:
            if window is None:
                sub_df = fund_df.copy()
            else:
                if total_months < window:
                    continue
                sub_df = fund_df.tail(window).reset_index(drop=True)

            if len(sub_df) < 6:
                continue

            returns = calculate_daily_returns(sub_df)
            if len(returns) < 3:
                continue

            vol = calculate_volatility(returns)
            sharpe = calculate_sharpe_ratio(returns)
            max_dd = calculate_max_drawdown(sub_df)
            cagr = calculate_cagr(sub_df)
            risk_score = calculate_risk_score(vol, sharpe, max_dd, cagr)

            features.append([vol, sharpe, max_dd, cagr])
            labels.append(_assign_label(risk_score))

    return np.array(features), np.array(labels)


def train_model():
    """Train RandomForestClassifier and save to disk."""
    os.makedirs(ML_DIR, exist_ok=True)

    X, y = _build_training_data()
    print(f"Training with {len(X)} samples across classes: {dict(zip(*np.unique(y, return_counts=True)))}")

    model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=5)
    model.fit(X, y)

    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")
    return model


def load_model():
    """Load trained model from disk, train if not exists."""
    if not os.path.exists(MODEL_PATH):
        return train_model()
    return joblib.load(MODEL_PATH)


def predict_risk(metrics: dict) -> str:
    """Predict risk category for a fund given its metrics."""
    model = load_model()
    features = np.array([[
        metrics["volatility"],
        metrics["sharpe_ratio"],
        metrics["max_drawdown"],
        metrics["cagr"]
    ]])
    prediction = model.predict(features)[0]
    return prediction


def get_feature_importance() -> dict:
    """Return feature importance from the trained model."""
    model = load_model()
    feature_names = ["volatility", "sharpe_ratio", "max_drawdown", "cagr"]
    importances = model.feature_importances_
    return dict(zip(feature_names, [round(float(v), 4) for v in importances]))
