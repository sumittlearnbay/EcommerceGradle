from .base import AIProvider
from .. import config
import google.generativeai as genai
from typing import AsyncGenerator

class GoogleProvider(AIProvider):
    def __init__(self):
        genai.configure(api_key=config.settings.google_api_key)
        self.model = genai.GenerativeModel('gemini-pro')

    async def get_response(self, question: str) -> AsyncGenerator[str, None]:
        response = await self.model.generate_content_async(question, stream=True)
        async for chunk in response:
            if chunk.text:
                yield chunk.text
