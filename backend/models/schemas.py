from pydantic import BaseModel
from typing import List, Optional


class FundMetrics(BaseModel):
    fund_name: str
    volatility: float
    sharpe_ratio: float
    max_drawdown: float
    cagr: float
    risk_score: float
    risk_category: str
    explanation: str


class FundHistory(BaseModel):
    dates: List[str]
    prices: List[float]
    fund_name: str


class CompareRequest(BaseModel):
    funds: List[str]


class CompareResult(BaseModel):
    funds: List[FundMetrics]


class QuestionnaireRequest(BaseModel):
    name: str
    email: Optional[str] = None
    age_group: str
    investment_horizon: str
    risk_tolerance: str
    investment_goal: str


class QuestionnaireResponse(BaseModel):
    profile_id: int
    risk_profile: str
    description: str


class UserProfile(BaseModel):
    id: int
    name: str
    email: Optional[str]
    age_group: str
    investment_horizon: str
    risk_tolerance: str
    investment_goal: str
    risk_profile: str


class RecommendationResponse(BaseModel):
    risk_profile: str
    recommended_funds: List[FundMetrics]
    explanation: str


class SimulateRequest(BaseModel):
    fund: str
    amount: float
    years: int


class SimulateResponse(BaseModel):
    fund: str
    initial_amount: float
    years: int
    cagr: float
    monthly_values: List[float]
    monthly_labels: List[str]
    final_value: float


class DashboardResponse(BaseModel):
    funds: List[FundMetrics]
    total_funds: int
