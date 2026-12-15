from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def get_staff_token():
    client.post("/api/auth/register", json={"username": "staff_test", "password": "123", "role": "staff"})
    res = client.post("/api/auth/login", json={"username": "staff_test", "password": "123"})
    return res.json()["access_token"]

def test_create_damaged_shipment_on_high_temp():
    token = get_staff_token()
    response = client.post("/api/shipments/", json={"tracking_number": "TRK-999", "product_id": 1, "quantity": 10, "destination": "الرياض", "recorded_temp": 12.0}, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["status"] == "DAMAGED"

def test_shipment_insufficient_quantity_fails():
    token = get_staff_token()
    response = client.post("/api/shipments/", json={"tracking_number": "TRK-888", "product_id": 1, "quantity": 99999, "destination": "جدة", "recorded_temp": 2.0}, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 400
