import os
from pathlib import Path

TEST_DB_PATH = Path(__file__).resolve().parent / "test_ec_site.db"
os.environ["EC_SITE_DATABASE_URL"] = f"sqlite:///{TEST_DB_PATH}"

if TEST_DB_PATH.exists():
    TEST_DB_PATH.unlink()

import pytest
from fastapi.testclient import TestClient

from app.database import engine
from app.main import app

client = TestClient(app)


@pytest.fixture(scope="session", autouse=True)
def cleanup_test_db():
    yield
    client.close()
    engine.dispose()
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()


def _register_and_login(email="user@example.com", password="password123"):
    res = client.post("/api/auth/register", json={"email": email, "password": password})
    assert res.status_code == 201, res.text
    token = res.json()["access_token"]
    return token


def test_get_products():
    res = client.get("/api/products/")
    assert res.status_code == 200
    products = res.json()
    assert isinstance(products, list)
    assert len(products) > 0
    assert {"id", "name", "price", "stock"} <= products[0].keys()


def test_register_login_and_me():
    token = _register_and_login("alice@example.com", "password123")
    assert token

    res = client.post("/api/auth/login", json={"email": "alice@example.com", "password": "password123"})
    assert res.status_code == 200
    token = res.json()["access_token"]

    res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert res.json()["email"] == "alice@example.com"


def test_register_duplicate_email_fails():
    _register_and_login("dup@example.com", "password123")
    res = client.post("/api/auth/register", json={"email": "dup@example.com", "password": "password123"})
    assert res.status_code == 400


def test_login_wrong_password_fails():
    _register_and_login("bob@example.com", "password123")
    res = client.post("/api/auth/login", json={"email": "bob@example.com", "password": "wrongpass"})
    assert res.status_code == 401


def test_cart_requires_auth():
    res = client.get("/api/cart/")
    assert res.status_code == 401


def test_cart_add_update_remove_and_checkout():
    token = _register_and_login("carol@example.com", "password123")
    headers = {"Authorization": f"Bearer {token}"}

    products = client.get("/api/products/").json()
    product = products[0]

    res = client.post("/api/cart/add", json={"product_id": product["id"], "quantity": 2}, headers=headers)
    assert res.status_code == 200
    cart = res.json()
    assert cart["total"] == product["price"] * 2
    assert cart["items"][0]["quantity"] == 2

    res = client.patch(f"/api/cart/items/{product['id']}", json={"quantity": 3}, headers=headers)
    assert res.status_code == 200
    assert res.json()["items"][0]["quantity"] == 3

    res = client.post("/api/orders/checkout", headers=headers)
    assert res.status_code == 201
    order = res.json()
    assert order["total"] == product["price"] * 3
    assert order["items"][0]["quantity"] == 3

    res = client.get("/api/cart/", headers=headers)
    assert res.json()["items"] == []

    res = client.get("/api/orders/", headers=headers)
    assert res.status_code == 200
    assert len(res.json()) == 1
    assert res.json()[0]["id"] == order["id"]


def test_checkout_with_empty_cart_fails():
    token = _register_and_login("dave@example.com", "password123")
    headers = {"Authorization": f"Bearer {token}"}
    res = client.post("/api/orders/checkout", headers=headers)
    assert res.status_code == 400
