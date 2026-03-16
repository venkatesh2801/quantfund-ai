"""Tests for financial feature engineering."""
import pytest
import numpy as np
import pandas as pd

from src.ml.feature_engineering import (
    compute_returns,
    compute_volatility,
    compute_sharpe_ratio,
    compute_max_drawdown,
    engineer_features,
    create_feature_matrix
)


class TestReturns:
    """Tests for return computation."""
    
    def test_compute_returns_basic(self):
        """Test returns calculation with known values."""
        prices = np.array([100.0, 110.0, 99.0, 108.9])
        returns = compute_returns(prices)
        expected = np.array([0.10, -0.1, 0.1])
        np.testing.assert_array_almost_equal(returns, expected, decimal=5)
    
    def test_compute_returns_requires_minimum_length(self):
        """Single price should raise error."""
        with pytest.raises(ValueError):
            compute_returns(np.array([100.0]))


class TestVolatility:
    """Tests for volatility calculation."""
    
    def test_volatility_computation(self):
        """Volatility should be positive."""
        prices = np.array([100.0, 102.0, 101.0, 103.0, 105.0])
        vol = compute_volatility(prices)
        assert vol > 0
    
    def test_volatility_with_flat_prices(self):
        """Flat prices should have zero volatility."""
        prices = np.array([100.0, 100.0, 100.0, 100.0])
        vol = compute_volatility(prices)
        assert vol == 0.0


class TestSharpeRatio:
    """Tests for Sharpe ratio calculation."""
    
    def test_sharpe_ratio_positive_return(self):
        """Upward trending prices should have positive Sharpe."""
        prices = np.array([100.0, 105.0, 110.0, 115.0, 120.0])
        sharpe = compute_sharpe_ratio(prices)
        assert sharpe > 0
    
    def test_sharpe_ratio_with_zero_volatility(self):
        """Zero volatility should return 0."""
        prices = np.array([100.0, 100.0, 100.0])
        sharpe = compute_sharpe_ratio(prices)
        assert sharpe == 0.0


class TestMaxDrawdown:
    """Tests for maximum drawdown calculation."""
    
    def test_max_drawdown_monotonic_increase(self):
        """Monotonic increase should have zero drawdown."""
        prices = np.array([100.0, 105.0, 110.0, 115.0, 120.0])
        dd = compute_max_drawdown(prices)
        assert dd == 0.0
    
    def test_max_drawdown_with_crash(self):
        """Price crash should show negative drawdown."""
        prices = np.array([100.0, 150.0, 75.0, 100.0])
        dd = compute_max_drawdown(prices)
        assert dd < 0
        assert dd > -1  # Max drawdown should be between -1 and 0


class TestEngineerFeatures:
    """Tests for full feature engineering."""
    
    def test_engineer_features_output(self):
        """Feature engineering should produce valid dict."""
        prices = np.array([100.0, 102.0, 101.0, 103.0, 105.0])
        features = engineer_features("TEST", prices)
        
        assert "symbol" in features
        assert features["symbol"] == "TEST"
        assert "volatility" in features
        assert "sharpe_ratio" in features
        assert "max_drawdown" in features
        assert all(isinstance(v, (int, float)) for k, v in features.items() if k != "symbol")


class TestFeatureMatrix:
    """Tests for batch feature processing."""
    
    def test_create_feature_matrix(self):
        """Feature matrix creation with multiple funds."""
        funds_data = [
            ("FUND1", np.array([100.0, 102.0, 101.0, 103.0])),
            ("FUND2", np.array([50.0, 55.0, 53.0, 56.0])),
        ]
        df, symbols = create_feature_matrix(funds_data)
        
        assert df.shape[0] == 2
        assert len(symbols) == 2
        assert symbols == ["FUND1", "FUND2"]
        assert "volatility" in df.columns
        assert "sharpe_ratio" in df.columns
        assert "max_drawdown" in df.columns
    
    def test_feature_matrix_skips_bad_data(self):
        """Bad data should be skipped gracefully."""
        funds_data = [
            ("FUND1", np.array([100.0, 102.0])),
            ("FUND2", np.array([50.0])),  # Too short, should fail
            ("FUND3", np.array([75.0, 76.0, 77.0])),
        ]
        df, symbols = create_feature_matrix(funds_data)
        
        # Only FUND1 and FUND3 should be included
        assert df.shape[0] == 2
