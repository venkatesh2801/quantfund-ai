"""Integration tests for API endpoints."""
import pytest
from fastapi.testclient import TestClient
from src.main import app


@pytest.fixture
def client():
    """Provide test client."""
    return TestClient(app)


class TestFundAnalysisEndpoint:
    """Test fund analysis API endpoints."""
    
    def test_fund_analysis_health(self, client):
        """Test fund analysis health check."""
        response = client.get("/api/funds/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "fund-analysis"
    
    def test_fund_analysis_valid_request(self, client):
        """Test fund analysis with valid price data."""
        prices = [100.0 + i * 0.5 for i in range(30)]  # 30 days of price data
        request_data = {
            "symbol": "VTSAX",
            "prices": prices,
            "dates": ["2025-01-01"] * len(prices),
        }
        response = client.post("/api/funds/analyze", json=request_data)
        assert response.status_code == 200
        data = response.json()
        assert data["symbol"] == "VTSAX"
        assert "returns" in data
        assert "volatility" in data
        assert "sharpe_ratio" in data
        assert "max_drawdown" in data
    
    def test_fund_analysis_insufficient_data(self, client):
        """Test fund analysis rejects insufficient data."""
        prices = [100.0 + i * 0.1 for i in range(10)]  # Only 10 days
        request_data = {
            "symbol": "VTSAX",
            "prices": prices,
            "dates": ["2025-01-01"] * len(prices),
        }
        response = client.post("/api/funds/analyze", json=request_data)
        # Pydantic validation returns 422 for validation errors
        assert response.status_code == 422


class TestRiskPredictionEndpoint:
    """Test risk prediction API endpoints."""
    
    def test_risk_health(self, client):
        """Test risk prediction health check."""
        response = client.get("/api/risk/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "risk-prediction"
    
    def test_predict_risk(self, client):
        """Test risk prediction for user."""
        response = client.get("/api/risk/predict/1")
        assert response.status_code == 200
        data = response.json()
        assert data["user_id"] == 1
        assert data["risk_level"] in ["CONSERVATIVE", "MODERATE", "AGGRESSIVE"]
        assert 0 <= data["risk_score"] <= 2
        assert 0 <= data["confidence"] <= 1
    
    def test_profile_risk(self, client):
        """Test risk profiling for user."""
        response = client.post("/api/risk/profile/2")
        assert response.status_code == 200
        data = response.json()
        assert data["user_id"] == 2
        assert "profile" in data
        assert "recommended_clusters" in data


class TestQuestionnaireEndpoint:
    """Test questionnaire API endpoints."""
    
    def test_questionnaire_health(self, client):
        """Test questionnaire health check."""
        response = client.get("/api/questionnaire/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "questionnaire"
    
    def test_submit_questionnaire_valid(self, client):
        """Test questionnaire submission with valid data."""
        request_data = {
            "user_id": 1,
            "age": 35,
            "annual_income": 100000.0,
            "investment_horizon_years": 20,
            "loss_tolerance": 0.6,
            "investment_experience": "INTERMEDIATE",
            "portfolio_size": 50000.0,
        }
        response = client.post("/api/questionnaire/submit", json=request_data)
        assert response.status_code == 200
        data = response.json()
        assert data["user_id"] == 1
        assert data["risk_category"] in ["CONSERVATIVE", "MODERATE", "AGGRESSIVE"]
        assert 0 <= data["risk_score"] <= 2
        assert isinstance(data["recommended_fund_clusters"], list)
        assert data["annual_rebalance_frequency"] > 0
    
    def test_submit_questionnaire_young_investor(self, client):
        """Test questionnaire for young investor (more risk tolerance)."""
        request_data = {
            "user_id": 2,
            "age": 25,
            "annual_income": 60000.0,
            "investment_horizon_years": 40,
            "loss_tolerance": 0.9,
            "investment_experience": "BEGINNER",
            "portfolio_size": 10000.0,
        }
        response = client.post("/api/questionnaire/submit", json=request_data)
        assert response.status_code == 200
        data = response.json()
        # Young with long horizon should be more aggressive
        assert data["risk_category"] in ["MODERATE", "AGGRESSIVE"]
    
    def test_submit_questionnaire_conservative_investor(self, client):
        """Test questionnaire for conservative investor."""
        request_data = {
            "user_id": 3,
            "age": 65,
            "annual_income": 80000.0,
            "investment_horizon_years": 5,
            "loss_tolerance": 0.1,
            "investment_experience": "BEGINNER",
            "portfolio_size": 500000.0,
        }
        response = client.post("/api/questionnaire/submit", json=request_data)
        assert response.status_code == 200
        data = response.json()
        # Old with short horizon should be conservative
        assert data["risk_category"] in ["CONSERVATIVE", "MODERATE"]
    
    def test_submit_questionnaire_invalid_age(self, client):
        """Test questionnaire rejects invalid age."""
        request_data = {
            "user_id": 4,
            "age": 17,  # Too young
            "annual_income": 100000.0,
            "investment_horizon_years": 20,
            "loss_tolerance": 0.6,
            "investment_experience": "INTERMEDIATE",
            "portfolio_size": 50000.0,
        }
        response = client.post("/api/questionnaire/submit", json=request_data)
        # Pydantic validation should catch this before our check
        assert response.status_code in [422, 400]


class TestMainAppHealth:
    """Test main app health endpoints."""
    
    def test_app_health(self, client):
        """Test main health endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
