import pytest
from unittest.mock import AsyncMock

@pytest.fixture
def mock_openai_provider(monkeypatch):
    mock_provider = AsyncMock()
    async def mock_get_response(question):
        yield f"Response for '{question}' from openai"
    mock_provider.get_response = mock_get_response
    monkeypatch.setitem(__import__("backend.ai_providers").__dict__["get_provider"].__globals__["__builtins__"], "open", lambda name: mock_provider if name == "openai" else __import__("backend.ai_providers").get_provider(name))
