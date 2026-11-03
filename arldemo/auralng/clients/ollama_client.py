
import os
import json
from typing import Any, Dict, List, Generator

import ollama

from .base_client import BaseClient


class OllamaClient(BaseClient):
    """
    Client for interacting with a local Ollama service.
    """

    def __init__(self, model: str, host: str = None):
        """
        Initializes the Ollama client.

        Args:
            model: The name of the model to use (e.g., 'llama2').
            host: The host address of the Ollama service. If not provided, it
                  will be read from the OLLAMA_HOST environment variable or
                  default to http://localhost:11434.
        """
        if not model:
            raise ValueError("A model name must be provided for the Ollama client.")
        self.model = model
        self.host = host or os.getenv("OLLAMA_HOST")
        self._client = ollama.Client(host=self.host)
        self._model_metadata = None  # Cache for metadata

    def list_models(self) -> List[str]:
        """
        Lists the available local models.

        Returns:
            A list of model names.
        """
        return [m['name'] for m in self._client.list()['models']]

    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        response = self._client.chat(
            model=self.model,
            messages=[{'role': 'user', 'content': prompt}]
        )
        return response['message']['content']

    def stream_chat(self, prompt: str) -> Generator[str, None, None]:
        """
        Sends a prompt to the model and streams the response.

        Args:
            prompt: The user's prompt.

        Yields:
            Chunks of the model's response.
        """
        stream = self._client.chat(
            model=self.model,
            messages=[{'role': 'user', 'content': prompt}],
            stream=True
        )
        for chunk in stream:
            if chunk['message']['content']:
                yield chunk['message']['content']

    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata for the specified model.

        Returns:
            A dictionary containing model metadata.
        """
        if self._model_metadata is None:
            self._model_metadata = self._client.show(self.model)
        return self._model_metadata

    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the Ollama service.

        Returns:
            A dictionary with health status information.
        """
        try:
            self._client.list()
            return {"status": "ok"}
        except Exception as e:
            return {"status": "error", "details": str(e)}

    def embeddings(self, text: str) -> List[float]:
        """
        Generates embeddings for the given text.

        Args:
            text: The text to embed.

        Returns:
            A list of floating-point numbers representing the embedding.
        """
        response = self._client.embeddings(model=self.model, prompt=text)
        return response['embedding']

    def supports_streaming(self) -> bool:
        """Ollama clients always support streaming."""
        return True

    def supports_tools(self) -> bool:
        """Tool support is model-dependent and not a first-class citizen in Ollama yet."""
        return False

    def supports_json(self) -> bool:
        """Ollama API supports forcing JSON output."""
        return True

    def supports_images(self) -> bool:
        """
        Checks if the model supports image inputs (e.g., LLaVA).
        """
        meta = self.metadata()
        family = meta.get('details', {}).get('family', '').lower()
        return 'llava' in family or 'vision' in family

if __name__ == '__main__':
    # Example usage:
    # Ensure the Ollama service is running.
    # Run 'ollama pull llama2' to get the model.
    try:
        # Select a model you have pulled with Ollama
        model_name = "llama2"
        client = OllamaClient(model=model_name)

        print(f"Health: {client.health()}")

        if client.health()['status'] == 'ok':
            print(f"Available models: {client.list_models()}")
            print(f"--- Metadata for {model_name} ---")
            meta = client.metadata()
            # Print first few lines of the modelfile
            modelfile = meta.get('modelfile', '').splitlines()[:5]
            print("Modelfile (first 5 lines):\\n" + "\\n".join(modelfile))
            print(f"Parameters: {meta.get('details', {}).get('parameter_size')}")
            print(f"Family: {meta.get('details', {}).get('family')}")
            print("--------------------")

            print(f"Supports Images: {client.supports_images()}")
            print(f"Supports JSON: {client.supports_json()}")

            # prompt = "Why is the sky blue?"
            # print(f"\\nChat response for '{prompt}':")
            # print(client.chat(prompt))

            # text_to_embed = "This is a test for embeddings."
            # embeddings = client.embeddings(text_to_embed)
            # print(f"\\nEmbeddings for '{text_to_embed}' (first 5): {embeddings[:5]}")

            # print("\\nStreaming response:")
            # for chunk in client.stream_chat("Tell me a short story about a curious cat."):
            #     print(chunk, end="", flush=True)
            # print()
        else:
            print("Ollama server is not running. Please start it to run the examples.")

    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please ensure the Ollama server is running and you have pulled the required model (e.g., 'ollama run llama2').")
