import pandas as pd
import numpy as np
from config import CSV_PATH, RISK_FREE_RATE


def load_all_data() -> pd.DataFrame:
    """Load entire CSV into a DataFrame."""
    df = pd.read_csv(CSV_PATH, parse_dates=["date"])
    df = df.sort_values(["fund_name", "date"]).reset_index(drop=True)
    return df


def load_fund_data(fund_name: str) -> pd.DataFrame:
    """Load data for a single fund."""
    df = load_all_data()
    fund_df = df[df["fund_name"] == fund_name].copy()
    fund_df = fund_df.sort_values("date").reset_index(drop=True)
    return fund_df


def get_available_funds() -> list:
    """Return list of unique fund names."""
    df = load_all_data()
    return sorted(df["fund_name"].unique().tolist())


def calculate_daily_returns(df: pd.DataFrame) -> pd.Series:
    """Compute daily percentage returns from close prices."""
    returns = df["close_price"].pct_change().dropna()
    return returns


def calculate_volatility(returns: pd.Series) -> float:
    """Annualized volatility (standard deviation of returns)."""
    monthly_vol = returns.std()
    annualized = monthly_vol * np.sqrt(12)  # monthly data
    return round(float(annualized), 4)


def calculate_sharpe_ratio(returns: pd.Series, risk_free: float = RISK_FREE_RATE) -> float:
    """Sharpe ratio = (annualized return - risk free rate) / annualized volatility."""
    mean_monthly = returns.mean()
    annualized_return = mean_monthly * 12
    monthly_vol = returns.std()
    annualized_vol = monthly_vol * np.sqrt(12)
    if annualized_vol == 0:
        return 0.0
    sharpe = (annualized_return - risk_free) / annualized_vol
    return round(float(sharpe), 4)


def calculate_max_drawdown(df: pd.DataFrame) -> float:
    """Maximum drawdown = largest peak-to-trough decline."""
    prices = df["close_price"].values
    peak = prices[0]
    max_dd = 0.0
    for price in prices:
        if price > peak:
            peak = price
        dd = (peak - price) / peak
        if dd > max_dd:
            max_dd = dd
    return round(float(max_dd), 4)


def calculate_cagr(df: pd.DataFrame) -> float:
    """Compound Annual Growth Rate from first to last price."""
    prices = df["close_price"].values
    start_price = prices[0]
    end_price = prices[-1]
    dates = df["date"].values
    start_date = pd.Timestamp(dates[0])
    end_date = pd.Timestamp(dates[-1])
    years = (end_date - start_date).days / 365.25
    if years <= 0 or start_price <= 0:
        return 0.0
    cagr = (end_price / start_price) ** (1 / years) - 1
    return round(float(cagr), 4)


def calculate_risk_score(volatility: float, sharpe: float, max_dd: float, cagr: float) -> float:
    """
    Weighted composite risk score (0–1 scale, higher = riskier).
    Formula: 0.3*vol_norm + 0.25*(1-sharpe_norm) + 0.25*dd_norm + 0.2*(1-cagr_norm)
    """
    vol_norm = min(volatility / 0.5, 1.0)
    sharpe_norm = max(min((sharpe + 1) / 4, 1.0), 0.0)
    dd_norm = min(max_dd / 0.6, 1.0)
    cagr_norm = max(min((cagr + 0.1) / 0.4, 1.0), 0.0)

    score = (0.30 * vol_norm +
             0.25 * (1 - sharpe_norm) +
             0.25 * dd_norm +
             0.20 * (1 - cagr_norm))
    return round(float(score), 4)


def explain_risk(fund_name: str, metrics: dict, category: str) -> str:
    """Generate human-readable explanation for risk classification."""
    parts = []
    parts.append(f"{fund_name} is classified as {category.upper()} risk.")

    if metrics["volatility"] > 0.25:
        parts.append(f"It has high annualized volatility of {metrics['volatility']:.2%}, indicating significant price swings.")
    elif metrics["volatility"] > 0.15:
        parts.append(f"It has moderate volatility of {metrics['volatility']:.2%}.")
    else:
        parts.append(f"It has low volatility of {metrics['volatility']:.2%}, indicating stable price movement.")

    if metrics["sharpe_ratio"] > 1.0:
        parts.append(f"The Sharpe ratio of {metrics['sharpe_ratio']:.2f} indicates strong risk-adjusted returns.")
    elif metrics["sharpe_ratio"] > 0.5:
        parts.append(f"The Sharpe ratio of {metrics['sharpe_ratio']:.2f} shows decent risk-adjusted performance.")
    else:
        parts.append(f"The Sharpe ratio of {metrics['sharpe_ratio']:.2f} suggests below-average risk-adjusted returns.")

    if metrics["max_drawdown"] > 0.3:
        parts.append(f"Maximum drawdown of {metrics['max_drawdown']:.2%} shows it experienced large losses from peak.")
    else:
        parts.append(f"Maximum drawdown of {metrics['max_drawdown']:.2%} is within acceptable range.")

    parts.append(f"CAGR of {metrics['cagr']:.2%} over the period.")
    return " ".join(parts)


def get_all_metrics(fund_name: str) -> dict:
    """Compute all metrics for a given fund."""
    df = load_fund_data(fund_name)
    if df.empty:
        raise ValueError(f"No data found for fund: {fund_name}")

    returns = calculate_daily_returns(df)
    vol = calculate_volatility(returns)
    sharpe = calculate_sharpe_ratio(returns)
    max_dd = calculate_max_drawdown(df)
    cagr = calculate_cagr(df)
    risk = calculate_risk_score(vol, sharpe, max_dd, cagr)

    metrics = {
        "fund_name": fund_name,
        "volatility": vol,
        "sharpe_ratio": sharpe,
        "max_drawdown": max_dd,
        "cagr": cagr,
        "risk_score": risk,
    }
    return metrics
