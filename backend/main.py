from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from routers import funds, comparison, questionnaire, recommendations, simulator
from services.ml_model import load_model

app = FastAPI(
    title="QuantFund AI",
    description="Intelligent Mutual Fund Risk & Recommendation System",
    version="1.0.0",
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(funds.router)
app.include_router(comparison.router)
app.include_router(questionnaire.router)
app.include_router(recommendations.router)
app.include_router(simulator.router)


@app.on_event("startup")
def startup():
    """Initialize database and pre-train ML model on startup."""
    init_db()
    load_model()


@app.get("/api/dashboard")
def dashboard():
    """Aggregated metrics for all funds."""
    from services.analytics import get_available_funds, get_all_metrics, explain_risk
    from services.ml_model import predict_risk

    fund_names = get_available_funds()
    fund_data = []
    for name in fund_names:
        metrics = get_all_metrics(name)
        risk_cat = predict_risk(metrics)
        explanation = explain_risk(name, metrics, risk_cat)
        fund_data.append({
            **metrics,
            "risk_category": risk_cat,
            "explanation": explanation,
        })

    return {"funds": fund_data, "total_funds": len(fund_data)}


@app.get("/")
def root():
    return {"message": "QuantFund AI API is running", "docs": "/docs"}
