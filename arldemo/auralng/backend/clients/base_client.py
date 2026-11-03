"""
===============================================================================
Base Client
===============================================================================
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Any, Generator, Optional


class BaseClient(ABC):

    def __init__(

        self,

        api_key: Optional[str] = None,

        model: Optional[str] = None,

        base_url: Optional[str] = None

    ):

        self.api_key = api_key

        self.model = model

        self.base_url = base_url

    ####################################################################
    # Provider
    ####################################################################

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass

    ####################################################################
    # Models
    ####################################################################

    @abstractmethod
    def list_models(self) -> List[str]:
        pass

    ####################################################################
    # Chat
    ####################################################################

    @abstractmethod
    def chat(self, prompt: str) -> str:
        pass

    ####################################################################
    # Streaming
    ####################################################################

    def stream_chat(
        self,
        prompt: str
    ) -> Generator[str, None, None]:

        if not self.capabilities()["streaming"]:

            raise NotImplementedError(
                "Streaming not supported."
            )

        yield self.chat(prompt)

    ####################################################################
    # Metadata
    ####################################################################

    @abstractmethod
    def metadata(self) -> Dict[str, Any]:
        pass

    ####################################################################
    # Health
    ####################################################################

    @abstractmethod
    def health(self) -> Dict[str, Any]:
        pass

    ####################################################################
    # Embeddings
    ####################################################################

    @abstractmethod
    def embeddings(
        self,
        text: str
    ) -> List[float]:
        pass

    ####################################################################
    # Capabilities
    ####################################################################

    @abstractmethod
    def capabilities(self) -> Dict[str, bool]:
        """
        Returns

        {
            "chat":True,
            "streaming":True,
            "vision":False,
            "audio":False,
            "json_mode":True,
            "tool_calling":True,
            "embeddings":True
        }
        """
        pass

    ####################################################################
    # Token Counter
    ####################################################################

    def count_tokens(
        self,
        text: str
    ) -> int:

        return len(text.split())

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
    # Ping
    ####################################################################

    def ping(self):

        return self.health()

    ####################################################################
    # String
    ####################################################################

    def __str__(self):

        return f"{self.provider_name} ({self.model})"