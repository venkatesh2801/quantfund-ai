from fastapi import APIRouter, HTTPException
from models.schemas import QuestionnaireRequest, QuestionnaireResponse, UserProfile
from services.risk_profiler import calculate_risk_profile, get_profile_description, save_profile, get_profile_by_id

router = APIRouter(prefix="/api", tags=["questionnaire"])


@router.post("/questionnaire", response_model=QuestionnaireResponse)
def submit_questionnaire(request: QuestionnaireRequest):
    """Submit risk profiling questionnaire."""
    answers = request.model_dump()
    risk_profile = calculate_risk_profile(answers)
    profile_id = save_profile(answers, risk_profile)
    description = get_profile_description(risk_profile)

    return QuestionnaireResponse(
        profile_id=profile_id,
        risk_profile=risk_profile,
        description=description,
    )


@router.get("/profile/{profile_id}", response_model=UserProfile)
def get_profile(profile_id: int):
    """Retrieve a saved user profile."""
    profile = get_profile_by_id(profile_id)
    if profile is None:
        raise HTTPException(status_code=404, detail="Profile not found")
    return UserProfile(**profile)
