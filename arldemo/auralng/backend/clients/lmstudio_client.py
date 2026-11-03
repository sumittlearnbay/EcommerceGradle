
import os
from typing import Any, Dict, List, Generator

from openai import OpenAI, APIError

from .base_client import BaseClient


class LMStudioClient(BaseClient):
    """
    Client for interacting with a local LM Studio server, which provides an
    OpenAI-compatible API.
    """

    def __init__(self, base_url: str = None, model: str = None):
        """
        Initializes the LMStudio client.

        Args:
            base_url: The base URL of the LM Studio server. If not provided, it
                      defaults to "http://localhost:1234/v1".
            model: The model to use. In LM Studio, this is often not required
                   as the loaded model is used by default.
        """
        self.base_url = base_url or "http://localhost:1234/v1"
        # The API key is not needed for a local LM Studio server
        self.client = OpenAI(base_url=self.base_url, api_key="not-needed")
        self.model = model
        self._model_info = None

    def list_models(self) -> List[str]:
        """
        Lists the models available on the LM Studio server.

        Returns:
            A list of model names (or IDs).
        """
        try:
            return [model.id for model in self.client.models.list().data]
        except APIError as e:
            print(f"Could not connect to LM Studio server at {self.base_url}. Is it running?")
            raise e

    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the loaded model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        response = self.client.chat.completions.create(
            model=self.model,  # The model parameter is often ignored by LM Studio
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )
        return response.choices[0].message.content

    def stream_chat(self, prompt: str) -> Generator[str, None, None]:
        """
        Sends a prompt to the model and streams the response.

        Args:
            prompt: The user's prompt.

        Yields:
            Chunks of the model's response.
        """
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            stream=True,
        )
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                yield chunk.choices[0].delta.content

    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata for the currently loaded model.
        """
        if self._model_info is None:
            try:
                # The model name is usually the first one in the list for the active model
                models = self.client.models.list().data
                if not models:
                    raise RuntimeError("No models found on the LM Studio server.")
                self.model = models[0].id
                self._model_info = self.client.models.retrieve(self.model).to_dict()
            except Exception as e:
                # Return a generic metadata structure on failure
                self._model_info = {"id": self.model or "unknown", "error": str(e)}
        return self._model_info

    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the LM Studio server.
        """
        try:
            self.client.models.list()
            return {"status": "ok"}
        except Exception as e:
            return {"status": "error", "details": str(e)}

    def embeddings(self, text: str) -> List[float]:
        """
        Generates embeddings for the given text if the loaded model supports it.
        """
        try:
            response = self.client.embeddings.create(
                input=[text],
                model=self.model  # Model might be required here
            )
            return response.data[0].embedding
        except Exception as e:
            raise NotImplementedError(f"The loaded model may not support embeddings. Error: {e}")


    def supports_streaming(self) -> bool:
        return True

    def supports_tools(self) -> bool:
        # LM Studio's OpenAI compatibility layer does not inherently support tools.
        return False

    def supports_json(self) -> bool:
        # Depends on the model, but the server itself has a response_format parameter.
        return True

    def supports_images(self) -> bool:
        # Depends on the loaded model (e.g., LLaVA). No standard way to check via API.
        return False


if __name__ == '__main__':
    # Example usage:
    # 1. Start LM Studio.
    # 2. Download a model (e.g., a GGUF model like Llama 2).
    # 3. Go to the "Local Server" tab and click "Start Server".
    print("--- LMStudioClient Example ---")
    try:
        # The client will connect to the default local server address
        client = LMStudioClient()

        print(f"Health: {client.health()}")

        if client.health()['status'] == 'ok':
            models = client.list_models()
            print(f"Loaded models: {models}")

            if models:
                # Use the first loaded model
                client.model = models[0]
                # metadata = client.metadata()
                # print(f"\\n--- Metadata for {client.model} ---")
                # print(f"  ID: {metadata.get('id')}")
                # print(f"  Owned by: {metadata.get('owned_by')}")
                # print("--------------------")

                # prompt = "What is the capital of Canada?"
                # print(f"\\nChat response for '{prompt}':")
                # print(client.chat(prompt))

                # print("\\nStreaming response:")
                # for chunk in client.stream_chat("Write a short poem about coding."):
                #     print(chunk, end="", flush=True)
                # print()

                # try:
                #     embedding = client.embeddings("This is a test.")
                #     print(f"\\nEmbedding (first 5 dims): {embedding[:5]}")
                # except NotImplementedError as e:
                #     print(f"\\nEmbeddings not supported or model not configured: {e}")
            else:
                print("\\nNo models seem to be loaded in LM Studio.")

    except APIError as e:
        print(f"\\nCould not connect to LM Studio server. Please ensure it is running on port 1234.")
    except Exception as e:
        print(f"\\nAn error occurred: {e}")
