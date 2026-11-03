from .base import AIProvider
from .. import config
import openai

class OpenAIProvider(AIProvider):
    def __init__(self):
        openai.api_key = config.settings.openai_api_key

    async def get_response(self, question: str) -> str:
        response = await openai.ChatCompletion.acreate(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": question}],
            stream=True
        )
        full_response = ""
        async for chunk in response:
            content = chunk.choices[0].delta.get("content", "")
            full_response += content
            yield content
