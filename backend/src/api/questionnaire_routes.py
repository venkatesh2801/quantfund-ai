"""Questionnaire and investor profile endpoints."""
from fastapi import APIRouter, HTTPException
import logging

from ..schemas.questionnaire import QuestionnaireRequest, InvestorProfile
from ..ml.models import RiskProfiler

router = APIRouter()
logger = logging.getLogger(__name__)

# Initialize profiler (in production, load trained models from persistence)
profiler = RiskProfiler()


@router.post("/submit", response_model=InvestorProfile)
async def submit_questionnaire(request: QuestionnaireRequest) -> InvestorProfile:
    """
    Submit investor risk questionnaire and receive profile analysis.
    
    Takes investor demographic and preference data and computes a risk
    profile with recommended fund clusters and rebalancing strategy.
    
    Args:
        request: QuestionnaireRequest with investor details
        
    Returns:
        InvestorProfile with computed risk assessment
        
    Raises:
        HTTPException: If questionnaire data is invalid or processing fails
    """
    try:
        # Validate questionnaire data
        if request.age < 18 or request.age > 120:
            raise ValueError("Invalid age provided")
        
        if request.investment_horizon_years < 1:
            raise ValueError("Investment horizon must be at least 1 year")
        
        # Compute risk score based on questionnaire responses
        # Formula: weighted sum of factors
        risk_score = compute_risk_score(request)
        
        # Determine risk category from risk score
        risk_category = determine_risk_category(risk_score)
        
        # Get recommended fund clusters
        # Try to use profiler's recommend_funds, fall back to simple clustering
        try:
            recommended_clusters = profiler.recommend_funds(risk_score)
        except Exception:
            # Fallback: simple cluster assignment based on risk score
            if risk_score < 0.67:
                recommended_clusters = [0, 1]  # Conservative clusters
            elif risk_score < 1.33:
                recommended_clusters = [1, 2]  # Moderate clusters
            else:
                recommended_clusters = [2, 3]  # Aggressive clusters
        
        # Determine rebalancing frequency
        rebalance_frequency = determine_rebalance_frequency(request.investment_horizon_years)
        
        return InvestorProfile(
            user_id=request.user_id,
            risk_category=risk_category,
            risk_score=risk_score,
            recommended_fund_clusters=recommended_clusters,
            diversification_strategy=get_diversification_strategy(risk_category),
            annual_rebalance_frequency=rebalance_frequency,
        )
        
    except ValueError as e:
        logger.error(f"Invalid questionnaire data for user {request.user_id}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error processing questionnaire for user {request.user_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to process questionnaire")


def compute_risk_score(request: QuestionnaireRequest) -> float:
    """
    Compute overall risk score from questionnaire responses.
    
    Scale: 0 (conservative) to 2 (aggressive)
    
    Args:
        request: QuestionnaireRequest with investor data
        
    Returns:
        Risk score between 0 and 2
    """
    # Weighting factors for different components
    age_factor = 0.2
    horizon_factor = 0.3
    loss_tolerance_factor = 0.3
    income_factor = 0.2
    
    # Normalize age (younger investors can take more risk)
    age_normalized = max(0, min(1, 1 - ((request.age - 18) / (65 - 18))))
    
    # Normalize investment horizon (longer horizon = more risk tolerance)
    horizon_normalized = min(request.investment_horizon_years / 30.0, 1.0)
    
    # Loss tolerance already normalized (0-1)
    loss_tolerance_normalized = float(request.loss_tolerance)
    
    # Normalize income (higher income = potentially higher risk tolerance)
    income_normalized = min(request.annual_income / 200000.0, 1.0)
    
    # Compute weighted risk score (0-2)
    risk_score = (
        float(age_normalized) * age_factor +
        float(horizon_normalized) * horizon_factor +
        float(loss_tolerance_normalized) * loss_tolerance_factor +
        float(income_normalized) * income_factor
    ) * 2  # Scale to 0-2 range
    
    return float(min(max(risk_score, 0.0), 2.0))  # Clamp to 0-2


def determine_risk_category(risk_score: float) -> str:
    """Determine risk category from numeric score."""
    if risk_score < 0.67:
        return "CONSERVATIVE"
    elif risk_score < 1.33:
        return "MODERATE"
    else:
        return "AGGRESSIVE"


def get_diversification_strategy(risk_category: str) -> str:
    """Return diversification strategy based on risk category."""
    strategies = {
        "CONSERVATIVE": "Focus on bonds (70%) and dividend stocks (30%)",
        "MODERATE": "Balanced portfolio with stocks (60%) and bonds (40%)",
        "AGGRESSIVE": "Growth-focused with stocks (85%) and alternative assets (15%)",
    }
    return strategies.get(risk_category, "Balanced approach")


def determine_rebalance_frequency(horizon_years: int) -> int:
    """Determine recommended annual rebalancing frequency."""
    if horizon_years <= 5:
        return 4  # Quarterly
    elif horizon_years <= 15:
        return 2  # Semi-annually
    else:
        return 1  # Annually


@router.get("/health")
async def health() -> dict:
    """Health check for questionnaire service."""
    return {"status": "healthy", "service": "questionnaire"}
