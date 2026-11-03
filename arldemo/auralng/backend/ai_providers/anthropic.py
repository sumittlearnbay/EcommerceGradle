from .base import AIProvider
from .. import config
import anthropic
from typing import AsyncGenerator

class AnthropicProvider(AIProvider):
    def __init__(self):
        self.client = anthropic.AsyncAnthropic(api_key=config.settings.anthropic_api_key)

    async def get_response(self, question: str) -> AsyncGenerator[str, None]:
        async with self.client.messages.stream(
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": question,
                }
            ],
            model="claude-3-opus-20240229",
        ) as stream:
            async for text in stream.text_stream:
                yield text
