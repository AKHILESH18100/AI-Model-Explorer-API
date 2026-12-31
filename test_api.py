from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to AI Model Explorer"
    }


def test_invalid_model_id():
    response = client.get("/models/abc")

    assert response.status_code == 422


def test_invalid_sort_order():
    response = client.get("/sort?order=xyz")

    assert response.status_code == 400