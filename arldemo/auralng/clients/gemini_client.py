
import os
from typing import Any, Dict, List, Generator

import google.generativeai as genai
from google.generativeai.types import GenerationConfig

from .base_client import BaseClient


class GeminiClient(BaseClient):
    """
    Client for interacting with the Google Gemini API.
    """

    def __init__(self, api_key: str = None, model: str = "gemini-pro"):
        """
        Initializes the Gemini client.

        Args:
            api_key: The Google API key. If not provided, it will be read from
                     the GOOGLE_API_KEY environment variable.
            model: The default model to use for chat completions.
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("Google API key not provided. Please set the GOOGLE_API_KEY environment variable.")
        genai.configure(api_key=self.api_key)

        if not model.startswith("models/"):
            self.model_name = f"models/{model}"
        else:
            self.model_name = model

        self.model = genai.GenerativeModel(self.model_name)
        self._model_info = None

    def list_models(self) -> List[str]:
        """
        Lists the available models from Google.

        Returns:
            A list of model names.
        """
        return [m.name for m in genai.list_models()]

    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the specified model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        response = self.model.generate_content(prompt)
        return response.text

    def stream_chat(self, prompt: str) -> Generator[str, None, None]:
        """
        Sends a prompt to the model and streams the response.

        Args:
            prompt: The user's prompt.

        Yields:
            Chunks of the model's response.
        """
        response = self.model.generate_content(prompt, stream=True)
        for chunk in response:
            yield chunk.text

    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata for the specified model.

        Returns:
            A dictionary containing model metadata.
        """
        if self._model_info is None:
            self._model_info = genai.get_model(self.model_name)
        # The returned object is not directly a dict, so we convert it.
        return {
            "name": self._model_info.name,
            "base_model_id": self._model_info.base_model_id,
            "version": self._model_info.version,
            "display_name": self._model_info.display_name,
            "description": self._model_info.description,
            "input_token_limit": self._model_info.input_token_limit,
            "output_token_limit": self._model_info.output_token_limit,
            "supported_generation_methods": self._model_info.supported_generation_methods,
            "temperature": self._model_info.temperature,
            "top_p": self._model_info.top_p,
            "top_k": self._model_info.top_k,
        }

    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the Google API by listing models.
        """
        try:
            genai.list_models()
            return {"status": "ok"}
        except Exception as e:
            return {"status": "error", "details": str(e)}

    def embeddings(self, text: str, model: str = "models/embedding-001") -> List[float]:
        """
        Generates embeddings for the given text.

        Args:
            text: The text to embed.
            model: The model to use for generating embeddings.

        Returns:
            A list of floating-point numbers representing the embedding.
        """
        return genai.embed_content(model=model, content=text)["embedding"]

    def supports_streaming(self) -> bool:
        """Checks if the model supports streaming responses."""
        return 'generateContent' in self.metadata().get('supported_generation_methods', [])

    def supports_tools(self) -> bool:
        """Checks if the model supports tools or function calling."""
        # Gemini models generally support function calling.
        return "gemini" in self.model_name

    def supports_json(self) -> bool:
        """Checks if the model can output in JSON format."""
        # While possible with prompting, it's not a guaranteed feature like in OpenAI's API.
        return False

    def supports_images(self) -> bool:
        """Checks if the model supports image inputs."""
        return "vision" in self.model_name or "gemini-pro-vision" in self.model_name


if __name__ == '__main__':
    # Example usage:
    # Make sure to set the GOOGLE_API_KEY environment variable.
    print("--- GeminiClient Example ---")
    try:
        # Use a model that supports a wide range of features for the example
        client = GeminiClient(model="gemini-pro")

        print(f"Health: {client.health()}")

        if client.health()['status'] == 'ok':
            # print(f"Available Models (first 5): {client.list_models()[:5]}")

            # metadata = client.metadata()
            # print(f"\\n--- Metadata for {client.model_name} ---")
            # print(f"  Description: {metadata.get('description')}")
            # print(f"  Input Token Limit: {metadata.get('input_token_limit')}")
            # print(f"  Supported Methods: {metadata.get('supported_generation_methods')}")
            # print("--------------------")

            # print(f"Supports Streaming: {client.supports_streaming()}")
            # print(f"Supports Tools: {client.supports_tools()}")
            # print(f"Supports Images: {client.supports_images()}")

            # prompt = "What is the difference between a star and a planet?"
            # print(f"\\nChat response for '{prompt}':")
            # print(client.chat(prompt))

            # text_to_embed = "The sun is a star."
            # embedding = client.embeddings(text_to_embed)
            # print(f"\\nEmbedding for '{text_to_embed}' (first 5 dims): {embedding[:5]}")

            # print("\\nStreaming response:")
            # for chunk in client.stream_chat("Write a haiku about the moon."):
            #     print(chunk, end="", flush=True)
            # print()

    except ValueError as e:
        print(f"\\nConfiguration Error: {e}")
    except Exception as e:
        print(f"\\nAn API error occurred: {e}")
