"""API router initialization."""
from fastapi import APIRouter

router = APIRouter()

from . import fund_routes, risk_routes, questionnaire_routes

router.include_router(fund_routes.router, prefix="/api/funds", tags=["funds"])
router.include_router(risk_routes.router, prefix="/api/risk", tags=["risk"])
router.include_router(questionnaire_routes.router, prefix="/api/questionnaire", tags=["questionnaire"])
