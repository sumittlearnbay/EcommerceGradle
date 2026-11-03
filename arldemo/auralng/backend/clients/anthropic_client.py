import os
import time
from typing import Dict, List, Any, Generator

import anthropic

from clients.base_client import BaseClient


class AnthropicClient(BaseClient):

    DEFAULT_MODEL = "claude-3-7-sonnet-latest"

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None
    ):

        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")

        if not self.api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY not configured."
            )

        self.model = model or self.DEFAULT_MODEL

        self.client = anthropic.Anthropic(
            api_key=self.api_key
        )

    ####################################################################
    # Provider
    ####################################################################

    @property
    def provider_name(self):

        return "Anthropic"

    ####################################################################
    # Models
    ####################################################################

    def list_models(self):

        return [

            "claude-3-7-sonnet-latest",

            "claude-3-5-sonnet-latest",

            "claude-3-5-haiku-latest"

        ]

    ####################################################################
    # Chat
    ####################################################################

    def chat(self, prompt: str):

        response = self.client.messages.create(

            model=self.model,

            max_tokens=1024,

            messages=[

                {

                    "role": "user",

                    "content": prompt

                }

            ]

        )

        return response.content[0].text

    ####################################################################
    # Streaming
    ####################################################################

    def stream_chat(
        self,
        prompt: str
    ) -> Generator[str, None, None]:

        with self.client.messages.stream(

            model=self.model,

            max_tokens=1024,

            messages=[

                {

                    "role": "user",

                    "content": prompt

                }

            ]

        ) as stream:

            for chunk in stream.text_stream:

                yield chunk

    ####################################################################
    # Metadata
    ####################################################################

    def metadata(self):

        return {

            "provider": "Anthropic",

            "model_name": self.model,

            "family": "Claude",

            "architecture": "Transformer",

            "context_window": 200000,

            "vision": True,

            "audio": False,

            "streaming": True,

            "tool_calling": True,

            "json_mode": False,

            "embeddings": False,

            "license": "Commercial",

            "knowledge_cutoff": None,

            "training_source": "Undisclosed"

        }

    ####################################################################
    # Health
    ####################################################################

    def health(self):

        start = time.perf_counter()

        try:

            self.client.messages.create(

                model=self.model,

                max_tokens=1,

                messages=[

                    {

                        "role": "user",

                        "content": "ping"

                    }

                ]

            )

            latency = (

                time.perf_counter() - start

            ) * 1000

            return {

                "status": "ok",

                "latency_ms": round(latency, 2)

            }

        except anthropic.AuthenticationError:

            return {

                "status": "authentication_error"

            }

        except anthropic.RateLimitError:

            return {

                "status": "rate_limit"

            }

        except Exception as ex:

            return {

                "status": "error",

                "details": str(ex)

            }

    ####################################################################
    # Embeddings
    ####################################################################

    def embeddings(self, text):

        raise NotImplementedError(

            "Anthropic currently has no public embeddings API."

        )

    ####################################################################
    # Capabilities
    ####################################################################

    def capabilities(self):

        return {

            "chat": True,

            "streaming": True,

            "vision": True,

            "audio": False,

            "tool_calling": True,

            "json_mode": False,

            "embeddings": False

        }