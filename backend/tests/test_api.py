from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_products():
    res = client.get("/products/")
    assert res.status_code == 200
    assert isinstance(res.json(), list)

def test_add_to_cart():
    res = client.post("/cart/add", json={"product_id": 1, "qty": 2})
    assert res.status_code == 200
    assert res.json()["message"] == "added"

def test_total():
    res = client.get("/cart/total")
    assert res.status_code == 200
    assert "total" in res.json()
