from fastapi import APIRouter, HTTPException
from services.analytics import get_all_metrics, get_available_funds, explain_risk
from services.ml_model import predict_risk
from models.schemas import FundMetrics, RecommendationResponse

router = APIRouter(prefix="/api", tags=["recommendations"])

PROFILE_TO_RISK = {
    "Conservative": ["low"],
    "Moderate": ["low", "moderate"],
    "Aggressive": ["moderate", "high"],
}


@router.get("/recommendations/{risk_profile}", response_model=RecommendationResponse)
def get_recommendations(risk_profile: str):
    """Get fund recommendations based on user risk profile."""
    if risk_profile not in PROFILE_TO_RISK:
        raise HTTPException(status_code=400, detail=f"Invalid risk profile: {risk_profile}")

    target_categories = PROFILE_TO_RISK[risk_profile]
    funds = get_available_funds()
    recommended = []

    for fund_name in funds:
        metrics = get_all_metrics(fund_name)
        risk_category = predict_risk(metrics)
        if risk_category in target_categories:
            explanation = explain_risk(fund_name, metrics, risk_category)
            recommended.append(FundMetrics(
                fund_name=metrics["fund_name"],
                volatility=metrics["volatility"],
                sharpe_ratio=metrics["sharpe_ratio"],
                max_drawdown=metrics["max_drawdown"],
                cagr=metrics["cagr"],
                risk_score=metrics["risk_score"],
                risk_category=risk_category,
                explanation=explanation,
            ))

    profile_explanations = {
        "Conservative": "Based on your conservative profile, we recommend funds with lower volatility and stable returns. These funds prioritize capital preservation.",
        "Moderate": "Based on your moderate profile, we recommend a mix of stable and growth-oriented funds. These offer balanced risk-reward characteristics.",
        "Aggressive": "Based on your aggressive profile, we recommend high-growth funds. These may have higher volatility but offer greater return potential.",
    }

    return RecommendationResponse(
        risk_profile=risk_profile,
        recommended_funds=recommended,
        explanation=profile_explanations[risk_profile],
    )
