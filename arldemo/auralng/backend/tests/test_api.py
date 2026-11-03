from fastapi.testclient import TestClient
from ..main import app

client = TestClient(app)

def test_create_and_get_provider():
    # Create a provider
    response = client.post("/providers/", json={"name": "openai", "config": {"api_key": "test_key"}})
    assert response.status_code == 200
    assert response.json()["name"] == "openai"

    # Get providers
    response = client.get("/providers/")
    assert response.status_code == 200
    assert len(response.json()) > 0
    assert response.json()[0]["name"] == "openai"
