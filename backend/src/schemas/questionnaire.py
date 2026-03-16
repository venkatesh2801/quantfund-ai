"""Questionnaire and investor profile schemas."""
from pydantic import BaseModel, Field
from typing import Optional


class QuestionnaireRequest(BaseModel):
    """Schema for investor risk questionnaire submission."""
    user_id: int = Field(..., description="User ID")
    age: int = Field(..., ge=18, le=120, description="Investor age in years")
    annual_income: float = Field(..., gt=0, description="Annual income in USD")
    investment_horizon_years: int = Field(..., ge=1, le=50, description="Investment horizon in years")
    loss_tolerance: float = Field(..., ge=0, le=1, description="Loss tolerance (0=Low, 1=High)")
    investment_experience: str = Field(..., description="Experience level: BEGINNER, INTERMEDIATE, or EXPERT")
    portfolio_size: float = Field(..., ge=0, description="Current portfolio value in USD")


class InvestorProfile(BaseModel):
    """Schema for investor profile response."""
    user_id: int = Field(..., description="User ID")
    risk_category: str = Field(..., description="Risk category: CONSERVATIVE, MODERATE, or AGGRESSIVE")
    risk_score: float = Field(..., ge=0, le=2, description="Overall risk score")
    recommended_fund_clusters: list = Field(..., description="List of recommended fund cluster IDs")
    diversification_strategy: Optional[str] = Field(None, description="Recommended diversification approach")
    annual_rebalance_frequency: int = Field(..., description="Recommended rebalancing frequency per year")
