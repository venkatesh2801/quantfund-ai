from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from .auth import jwt
from .api import fund_routes, risk_routes, questionnaire_routes

app = FastAPI(
    title="QuantFund AI",
    description="Intelligent mutual fund analysis and risk profiling",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

# Include API routers
app.include_router(fund_routes.router, prefix="/api/funds", tags=["funds"])
app.include_router(risk_routes.router, prefix="/api/risk", tags=["risk"])
app.include_router(questionnaire_routes.router, prefix="/api/questionnaire", tags=["questionnaire"])

@app.get("/health")
def health():
    return {"status": "ok"}

# Dummy user store for example purposes
_fake_users = {"alice": {"username": "alice", "hashed_password": "secret"}}

def verify_password(plain: str, hashed: str) -> bool:
    # placeholder: in real code use bcrypt
    return plain == hashed

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = _fake_users.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    token = jwt.create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}

# Dependency example
async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode_token(token)
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication")

@app.get("/protected")
def protected_route(user=Depends(get_current_user)):
    return {"user": user}
