from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, hasanain!"}


def test_create_and_read_item():
    response = client.post("/items/", json={"name": "Test", "price": 9.99})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test"
    assert data["price"] == 9.99

    item_id = data["id"]
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == item_id
