from fastapi.testclient import TestClient
from ..main import app
import pytest

client = TestClient(app)

@pytest.mark.asyncio
async def test_ask_question():
    with client.websocket_connect("/ws/ask/") as websocket:
        websocket.send_json({"text": "hello", "provider": "openai"})
        response = websocket.receive_text()
        assert "Response for 'hello' from openai" in response
