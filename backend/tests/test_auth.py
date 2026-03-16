from fastapi.testclient import TestClient
from src.auth.jwt import create_access_token, decode_token
from src.main import app

client = TestClient(app)

def test_jwt_creation_and_decoding():
    data = {"sub": "user1"}
    token = create_access_token(data)
    assert token is not None
    decoded = decode_token(token)
    assert decoded["sub"] == "user1"
    assert "exp" in decoded


def test_token_endpoint():
    # using fake user alice/secret defined in main
    response = client.post("/token", data={"username": "alice", "password": "secret"})
    assert response.status_code == 200
    json = response.json()
    assert "access_token" in json
    assert json["token_type"] == "bearer"


def test_protected_route_requires_token():
    response = client.get("/protected")
    assert response.status_code == 401


def test_protected_route_with_token():
    login = client.post("/token", data={"username": "alice", "password": "secret"}).json()
    token = login["access_token"]
    response = client.get("/protected", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert data["user"]["sub"] == "alice"
