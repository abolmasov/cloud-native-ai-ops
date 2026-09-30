from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_infer():
    resp = client.post("/infer", json={"prompt": "hello"})
    assert resp.status_code == 200
    assert "hello" in resp.json()["output"]
