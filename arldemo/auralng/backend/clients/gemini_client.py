"""
===============================================================================
Gemini Client
Google AI (google-genai SDK)
===============================================================================
"""

import os
import time
from typing import Dict, List, Any, Generator

from google import genai

from clients.base_client import BaseClient


class GeminiClient(BaseClient):

    DEFAULT_MODEL = "gemini-2.5-flash"

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None
    ):

        super().__init__(
            api_key=api_key,
            model=model or self.DEFAULT_MODEL
        )

        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")

        if not self.api_key:
            raise ValueError(
                "GOOGLE_API_KEY not configured."
            )

        self.client = genai.Client(
            api_key=self.api_key
        )

    ####################################################################
    # Provider
    ####################################################################

    @property
    def provider_name(self):

        return "Google"

    ####################################################################
    # Models
    ####################################################################

    def list_models(self) -> List[str]:

        models = []

        try:

            for m in self.client.models.list():

                if hasattr(m, "name"):

                    models.append(m.name)

        except Exception:

            models = [

                "gemini-2.5-flash",

                "gemini-2.5-pro"

            ]

        return sorted(models)

    ####################################################################
    # Chat
    ####################################################################

    def chat(self, prompt: str) -> str:

        response = self.client.models.generate_content(

            model=self.model,

            contents=prompt

        )

        return response.text

    ####################################################################
    # Streaming
    ####################################################################

    def stream_chat(
        self,
        prompt: str
    ) -> Generator[str, None, None]:

        stream = self.client.models.generate_content_stream(

            model=self.model,

            contents=prompt

        )

        for chunk in stream:

            if getattr(chunk, "text", None):

                yield chunk.text

    ####################################################################
    # Metadata
    ####################################################################

    def metadata(self) -> Dict[str, Any]:

        return {

            "provider": "Google",

            "model_name": self.model,

            "family": "Gemini",

            "architecture": "Transformer",

            "context_window": None,

            "max_output_tokens": None,

            "vision": True,

            "audio": True,

            "streaming": True,

            "tool_calling": True,

            "json_mode": True,

            "embeddings": True,

            "license": "Commercial",

            "knowledge_cutoff": None,

            "training_source": "Google"

        }

    ####################################################################
    # Health
    ####################################################################

    def health(self) -> Dict[str, Any]:

        start = time.perf_counter()

        try:

            self.client.models.generate_content(

                model=self.model,

                contents="ping"

            )

            latency = (

                time.perf_counter() - start

            ) * 1000

            return {

                "status": "ok",

                "latency_ms": round(latency, 2)

            }

        except Exception as ex:

            return {

                "status": "error",

                "details": str(ex)

            }

    ####################################################################
    # Embeddings
    ####################################################################

    def embeddings(
        self,
        text: str
    ) -> List[float]:

        response = self.client.models.embed_content(

            model="text-embedding-004",

            contents=text

        )

        return response.embeddings[0].values

    ####################################################################
    # Capabilities
    ####################################################################

    def capabilities(self):

        return {

            "chat": True,

            "streaming": True,

            "vision": True,

            "audio": True,

            "video": False,

            "tool_calling": True,

            "json_mode": True,

            "embeddings": True,

            "image_generation": False

        }

    ####################################################################
    # Cost Estimation
    ####################################################################

    def estimate_cost(
        self,
        input_tokens: int,
        output_tokens: int
    ) -> float:

        return 0.0

    ####################################################################
    # Token Count
    ####################################################################

    def count_tokens(
        self,
        text: str
    ) -> int:

        try:

            response = self.client.models.count_tokens(

                model=self.model,

                contents=text

            )

            return response.total_tokens

        except Exception:

            return super().count_tokens(text)