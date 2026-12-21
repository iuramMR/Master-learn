from fastapi.testclient import TestClient
import pytest

from app import app, words

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_words():
    words.clear()
    yield
    words.clear()


def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_add_word_ok():
    r = client.post('/words', json={"word": "Apple ", "meaning": "  苹果 "})
    assert r.status_code == 200
    assert r.json() == {"word": "apple", "meaning": "苹果", "total": 1}


def test_add_duplicate():
    client.post('/words', json={"word": "Apple ", "meaning": "  苹果 "})
    r = client.post('/words', json={"word": " apple", "meaning": "苹果"})
    assert r.status_code == 400
    assert r.json()["detail"]["code"] == "WORD_EXISTS"


def test_empty_word():
    r = client.post('/words', json={"word": "   ", "meaning": "苹果"})
    assert r.status_code == 400
    assert r.json()["detail"]["code"] == "EMPTY_WORD"


def test_empty_meaning():
    r = client.post('/words', json={"word": "banana", "meaning": "  "})
    assert r.status_code == 400
    assert r.json()["detail"]["code"] == "EMPTY_MEANING"


def test_missing_field():
    r = client.post('/words', json={"word": "banana"})
    assert r.status_code == 422


def test_list_words():
    client.post('/words', json={"word": "apple", "meaning": "苹果"})
    client.post('/words', json={"word": "banana", "meaning": "香蕉"})
    r = client.get('/words')
    assert r.status_code == 200
    assert r.json() == {
        "words": [
            {"word": "apple", "meaning": "苹果"},
            {"word": "banana", "meaning": "香蕉"},
        ],
        "total": 2,
    }
