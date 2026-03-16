"""Risk prediction schemas."""
from pydantic import BaseModel, Field


class RiskPredictionResponse(BaseModel):
    """Schema for risk prediction response."""
    user_id: int = Field(..., description="User ID")
    risk_level: str = Field(..., description="Risk level: CONSERVATIVE, MODERATE, or AGGRESSIVE")
    risk_score: float = Field(..., ge=0, le=2, description="Numeric risk score (0=Conservative, 1=Moderate, 2=Aggressive)")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score for prediction")
