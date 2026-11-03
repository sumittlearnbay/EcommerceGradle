
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Generator

class BaseClient(ABC):
    """
    Abstract base class for all AI model clients.
    """

    @abstractmethod
    def list_models(self) -> List[str]:
        """
        Lists the available models.

        Returns:
            A list of model names.
        """
        pass

    @abstractmethod
    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        pass

    @abstractmethod
    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata about the model.

        Returns:
            A dictionary containing model metadata.
        """
        pass

    @abstractmethod
    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the client or model endpoint.

        Returns:
            A dictionary with health status information.
        """
        pass

    @abstractmethod
    def embeddings(self, text: str) -> List[float]:
        """
        Generates embeddings for the given text.

        Args:
            text: The text to embed.

        Returns:
            A list of floating-point numbers representing the embedding.
        """
        pass

    @abstractmethod
    def supports_streaming(self) -> bool:
        """
        Checks if the model supports streaming responses.

        Returns:
            True if streaming is supported, False otherwise.
        """
        pass

    @abstractmethod
    def supports_tools(self) -> bool:
        """
        Checks if the model supports tools or function calling.

        Returns:
            True if tools are supported, False otherwise.
        """
        pass

    @abstractmethod
    def supports_json(self) -> bool:
        """
        Checks if the model can output in JSON format.

        Returns:
            True if JSON output is supported, False otherwise.
        """
        pass

    @abstractmethod
    def supports_images(self) -> bool:
        """
        Checks if the model supports image inputs.

        Returns:
            True if image inputs are supported, False otherwise.
        """
        pass

    def stream_chat(self, prompt: str) -> Generator[str, None, None]:
        """
        Sends a prompt to the model and streams the response.

        Args:
            prompt: The user's prompt.

        Yields:
            Chunks of the model's response.
        """
        if not self.supports_streaming():
            raise NotImplementedError("This client does not support streaming.")
        yield self.chat(prompt)
