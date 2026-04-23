import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)


class FakeRedis:
    def __init__(self):
        self.store = {}

    def get(self, key):
        return self.store.get(key)

    def set(self, key, value, ex=None):
        self.store[key] = int(value)

    def incr(self, key):
        self.store[key] += 1


@pytest.fixture
def mock_redis():
    fake = FakeRedis()
    with patch("app.rate_limiter.r", fake):
        yield fake

def test_anon_not_limited(mock_redis):
    response = client.get("/books/")
    assert response.status_code in (401, 200)  


def test_anon_limited(mock_redis):
    for _ in range(2):
        client.get("/books/")

    response = client.get("/books/")
    assert response.status_code == 429


def get_token():
    response = client.post(
        "/auth/login",
        data={"username": "admin", "password": "1234"}
    )
    return response.json()["access_token"]


def test_auth_not_limited(mock_redis):
    token = get_token()

    response = client.get(
        "/books/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200


def test_auth_limited(mock_redis):
    token = get_token()

    for _ in range(10):
        client.get(
            "/books/",
            headers={"Authorization": f"Bearer {token}"}
        )

    response = client.get(
        "/books/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 429