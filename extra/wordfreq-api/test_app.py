from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json() == {'status': 'ok'}

def test_analyze_ok():
    r = client.post("/analyze", json={"text": "the quick brown fox the fox", "n": 3})
    assert r.status_code == 200
    assert r.json()["top"] == [["fox", 2], ["the", 2], ["brown", 1]]


def test_analyze_empty_text():
    r = client.post("/analyze", json={"text": "   ", "n": 3})
    assert r.status_code == 400
    assert r.json()["detail"]["code"] == "EMPTY_TEXT"


def test_n_too_large():
    r = client.post("/analyze", json={"text": "hello world", "n": 1000})
    assert r.status_code == 422


def test_n_too_small():
    r = client.post("/analyze", json={"text": "hello world", "n": 0})
    assert r.status_code == 422
