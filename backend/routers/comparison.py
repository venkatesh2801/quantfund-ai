from fastapi import APIRouter, HTTPException
from services.analytics import get_all_metrics, explain_risk
from services.ml_model import predict_risk
from models.schemas import CompareRequest, CompareResult, FundMetrics

router = APIRouter(prefix="/api", tags=["comparison"])


@router.post("/compare", response_model=CompareResult)
def compare_funds(request: CompareRequest):
    """Compare 2-3 funds by their metrics."""
    if len(request.funds) < 2 or len(request.funds) > 3:
        raise HTTPException(status_code=400, detail="Select 2 or 3 funds to compare")

    results = []
    for fund_name in request.funds:
        try:
            metrics = get_all_metrics(fund_name)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))

        risk_category = predict_risk(metrics)
        explanation = explain_risk(fund_name, metrics, risk_category)

        results.append(FundMetrics(
            fund_name=metrics["fund_name"],
            volatility=metrics["volatility"],
            sharpe_ratio=metrics["sharpe_ratio"],
            max_drawdown=metrics["max_drawdown"],
            cagr=metrics["cagr"],
            risk_score=metrics["risk_score"],
            risk_category=risk_category,
            explanation=explanation,
        ))

    return CompareResult(funds=results)
