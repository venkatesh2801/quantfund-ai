from fastapi import APIRouter, HTTPException
from services.analytics import get_all_metrics, load_fund_data, get_available_funds, explain_risk
from services.ml_model import predict_risk
from models.schemas import FundMetrics, FundHistory

router = APIRouter(prefix="/api/funds", tags=["funds"])


@router.get("", response_model=list)
def list_funds():
    """List all available fund names."""
    return get_available_funds()


@router.get("/{fund_name}", response_model=FundMetrics)
def get_fund_analysis(fund_name: str):
    """Get full metrics and risk classification for a fund."""
    try:
        metrics = get_all_metrics(fund_name)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    risk_category = predict_risk(metrics)
    explanation = explain_risk(fund_name, metrics, risk_category)

    return FundMetrics(
        fund_name=metrics["fund_name"],
        volatility=metrics["volatility"],
        sharpe_ratio=metrics["sharpe_ratio"],
        max_drawdown=metrics["max_drawdown"],
        cagr=metrics["cagr"],
        risk_score=metrics["risk_score"],
        risk_category=risk_category,
        explanation=explanation,
    )


@router.get("/{fund_name}/history", response_model=FundHistory)
def get_fund_history(fund_name: str):
    """Get historical price data for a fund."""
    df = load_fund_data(fund_name)
    if df.empty:
        raise HTTPException(status_code=404, detail=f"No data for fund: {fund_name}")

    return FundHistory(
        fund_name=fund_name,
        dates=[d.strftime("%Y-%m-%d") for d in df["date"]],
        prices=df["close_price"].tolist(),
    )
