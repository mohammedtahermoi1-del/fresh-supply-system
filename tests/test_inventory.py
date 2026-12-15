from fastapi.testclient import TestClient
from main import app
import datetime

client = TestClient(app)

def get_admin_token():
    client.post("/api/auth/register", json={"username": "admin_test", "password": "123", "role": "admin"})
    res = client.post("/api/auth/login", json={"username": "admin_test", "password": "123"})
    return res.json()["access_token"]

def test_register_product_success():
    token = get_admin_token()
    future_date = (datetime.datetime.utcnow() + datetime.timedelta(days=10)).isoformat()
    response = client.post("/api/inventory/products", json={"sku": "MILK-001", "name": "حليب طازج", "category": "ألبان", "quantity": 100, "max_temperature": 4.0, "expiry_date": future_date}, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200

def test_register_duplicate_sku_fails():
    token = get_admin_token()
    future_date = (datetime.datetime.utcnow() + datetime.timedelta(days=10)).isoformat()
    response = client.post("/api/inventory/products", json={"sku": "MILK-001", "name": "حليب مكرر", "category": "ألبان", "quantity": 50, "max_temperature": 4.0, "expiry_date": future_date}, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 400

def test_temperature_alert():
    response = client.get("/api/inventory/products/1/audit?current_temp=8.5")
    assert response.status_code == 200
    assert response.json()["status"] == "ALERT"

def test_unauthorized_product_creation():
    response = client.post("/api/inventory/products", json={"sku": "APPLE-01", "name": "تفاح", "category": "فواكه", "quantity": 20, "max_temperature": 5.0, "expiry_date": datetime.datetime.utcnow().isoformat()})
    assert response.status_code in [401, 403]
