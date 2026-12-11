import pytest
from fastapi.testclient import TestClient

from recsys.api.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["version"] == "0.1.0"


def test_recommend_default():
    response = client.get(
        "/recommend",
        params={"user_id": "U123"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["user_id"] == "U123"
    assert len(data["items"]) == 10
    assert data["model_version"] == "placeholder-v1"


def test_recommend_k():
    response = client.get(
        "/recommend",
        params={"user_id": "U123", "k": 3},
    )

    assert response.status_code == 200
    assert len(response.json()["items"]) == 3


def test_muted_category():
    response = client.get(
        "/recommend",
        params={
            "user_id": "U123",
            "k": 5,
            "muted": "sports",
        },
    )

    assert response.status_code == 200

    items = response.json()["items"]

    assert len(items) == 5
    assert all(item["category"] != "sports" for item in items)


def test_popularity_ranking():
    response = client.get(
        "/recommend",
        params={"user_id": "U123"},
    )

    assert response.status_code == 200

    scores = [item["score"] for item in response.json()["items"]]

    assert scores == sorted(scores, reverse=True)


@pytest.mark.parametrize("k", [-1, 0, 51, "hello"])
def test_invalid_k(k):
    response = client.get(
        "/recommend",
        params={"user_id": "U123", "k": k},
    )

    assert response.status_code == 422


def test_missing_user_id():
    response = client.get("/recommend")

    assert response.status_code == 422


def test_unknown_user():
    response = client.get(
        "/recommend",
        params={"user_id": "UNKNOWN"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["user_id"] == "UNKNOWN"
    assert len(data["items"]) == 10

    known_user = client.get(
        "/recommend",
        params={"user_id": "U123"},
    )

    assert known_user.status_code == 200
    assert data["items"] == known_user.json()["items"]


def test_response_schema():
    response = client.get(
        "/recommend",
        params={"user_id": "U123"},
    )

    assert response.status_code == 200

    required_fields = {
        "news_id",
        "title",
        "category",
        "score",
        "reason",
    }

    for item in response.json()["items"]:
        assert required_fields.issubset(item)
        assert isinstance(item["score"], (int, float))
