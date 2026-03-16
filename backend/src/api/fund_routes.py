"""Fund analysis endpoints."""
from fastapi import APIRouter, HTTPException
from typing import List
import logging

from ..schemas.fund import FundAnalysisRequest, FundAnalysisResponse
from ..ml.feature_engineering import engineer_features

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/analyze", response_model=FundAnalysisResponse)
async def analyze_fund(request: FundAnalysisRequest) -> FundAnalysisResponse:
    """
    Analyze a mutual fund and compute financial metrics.
    
    Takes historical price data and computes returns, volatility, Sharpe ratio,
    and maximum drawdown for the fund.
    
    Args:
        request: FundAnalysisRequest containing symbol, prices, and dates
        
    Returns:
        FundAnalysisResponse with computed metrics
        
    Raises:
        HTTPException: If prices list is too short or data is invalid
    """
    try:
        if len(request.prices) < 20:
            raise HTTPException(
                status_code=400,
                detail="Minimum 20 price data points required"
            )
        
        # Call feature engineering to compute metrics
        features = engineer_features(request.symbol, request.prices)
        
        return FundAnalysisResponse(
            symbol=request.symbol,
            returns=features.get("returns", 0.0),
            volatility=features.get("volatility", 0.0),
            sharpe_ratio=features.get("sharpe_ratio", 0.0),
            max_drawdown=features.get("max_drawdown", 0.0),
        )
        
    except ValueError as e:
        logger.error(f"Invalid fund data for {request.symbol}: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error analyzing fund {request.symbol}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/health")
async def health() -> dict:
    """Health check for fund analysis service."""
    return {"status": "healthy", "service": "fund-analysis"}
