from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_drift_requires_auth():
    response = client.get(
        "/drift/test",
        headers={
            "x-tenant-id": "tenant-test"
        }
    )
    assert response.status_code == 401
