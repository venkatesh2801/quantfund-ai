"""Fund-related schemas."""
from typing import List
from pydantic import BaseModel, ConfigDict, Field


class FundCreate(BaseModel):
    """Schema for creating a mutual fund."""
    symbol: str = Field(..., min_length=1, max_length=10, description="Fund ticker symbol")
    name: str = Field(..., min_length=1, max_length=200, description="Fund name")
    expense_ratio: float = Field(..., ge=0, le=100, description="Expense ratio as percentage")
    inception_date: str = Field(..., description="Fund inception date (YYYY-MM-DD)")


class FundResponse(BaseModel):
    """Schema for fund response."""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    symbol: str
    name: str
    expense_ratio: float
    inception_date: str


class FundAnalysisRequest(BaseModel):
    """Schema for requesting fund analysis."""
    symbol: str = Field(..., description="Fund ticker symbol")
    prices: List[float] = Field(..., min_length=20, description="Historical daily prices (minimum 20 days)")
    dates: List[str] = Field(..., description="Dates corresponding to prices (YYYY-MM-DD format)")


class FundAnalysisResponse(BaseModel):
    """Schema for fund analysis response."""
    symbol: str
    returns: float = Field(..., description="Daily return percentage")
    volatility: float = Field(..., description="Annualized volatility")
    sharpe_ratio: float = Field(..., description="Sharpe ratio (risk-adjusted return)")
    max_drawdown: float = Field(..., description="Maximum drawdown percentage")
