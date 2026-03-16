from fastapi import APIRouter, HTTPException
from models.schemas import SimulateRequest, SimulateResponse
from services.simulator import simulate_growth

router = APIRouter(prefix="/api", tags=["simulator"])


@router.post("/simulate", response_model=SimulateResponse)
def simulate(request: SimulateRequest):
    """Simulate portfolio growth."""
    try:
        result = simulate_growth(request.fund, request.amount, request.years)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    return SimulateResponse(**result)
