"""Financial feature engineering module for fund analysis."""
import numpy as np
import pandas as pd
from typing import List, Dict, Tuple


def compute_returns(prices: np.ndarray) -> np.ndarray:
    """
    Compute period-over-period returns from price series.
    
    Args:
        prices: 1D array of historical prices
    
    Returns:
        Array of percentage returns
    """
    if len(prices) < 2:
        raise ValueError("Price series must have at least 2 values")
    return np.diff(prices) / prices[:-1]


def compute_volatility(prices: np.ndarray, periods: int = 252) -> float:
    """
    Compute annualized volatility from price series.
    
    Args:
        prices: 1D array of historical prices
        periods: Trading periods per year (default 252 for daily data)
    
    Returns:
        Annualized volatility
    """
    returns = compute_returns(prices)
    return float(np.std(returns) * np.sqrt(periods))


def compute_sharpe_ratio(prices: np.ndarray, risk_free_rate: float = 0.02, periods: int = 252) -> float:
    """
    Compute Sharpe ratio from price series.
    
    Args:
        prices: 1D array of historical prices
        risk_free_rate: Annual risk-free rate (default 2%)
        periods: Trading periods per year
    
    Returns:
        Sharpe ratio
    """
    returns = compute_returns(prices)
    mean_return = np.mean(returns) * periods
    volatility = compute_volatility(prices, periods)
    if volatility == 0:
        return 0.0
    return float((mean_return - risk_free_rate) / volatility)


def compute_max_drawdown(prices: np.ndarray) -> float:
    """
    Compute maximum drawdown from price series.
    
    Args:
        prices: 1D array of historical prices
    
    Returns:
        Maximum drawdown as negative decimal (e.g., -0.30 for 30%)
    """
    if len(prices) == 0:
        raise ValueError("Price series cannot be empty")
    
    cumulative_returns = np.cumprod(1 + compute_returns(prices))
    running_max = np.maximum.accumulate(cumulative_returns)
    drawdown = (cumulative_returns - running_max) / running_max
    return float(np.min(drawdown))


def engineer_features(
    symbol: str,
    prices: np.ndarray,
    risk_free_rate: float = 0.02
) -> Dict[str, float]:
    """
    Compute all financial features for a fund.
    
    Args:
        symbol: Fund symbol/identifier
        prices: Historical price series
        risk_free_rate: Annual risk-free rate
    
    Returns:
        Dictionary with feature names and values
    """
    features = {
        "symbol": symbol,
        "volatility": compute_volatility(prices),
        "sharpe_ratio": compute_sharpe_ratio(prices, risk_free_rate),
        "max_drawdown": compute_max_drawdown(prices),
    }
    return features


def create_feature_matrix(
    funds_data: List[Tuple[str, np.ndarray]]
) -> Tuple[pd.DataFrame, List[str]]:
    """
    Create a feature matrix from multiple funds.
    
    Args:
        funds_data: List of (symbol, prices) tuples
    
    Returns:
        Tuple of (feature_dataframe, symbols_list)
    """
    features_list = []
    symbols = []
    
    for symbol, prices in funds_data:
        try:
            features = engineer_features(symbol, prices)
            features_list.append(features)
            symbols.append(symbol)
        except Exception as e:
            # Log and skip funds with insufficient/bad data
            print(f"Warning: Could not engineer features for {symbol}: {e}")
            continue
    
    df = pd.DataFrame(features_list)
    # Drop symbol column for modeling; keep symbols list separately
    feature_cols = [col for col in df.columns if col != "symbol"]
    return df[feature_cols], symbols
