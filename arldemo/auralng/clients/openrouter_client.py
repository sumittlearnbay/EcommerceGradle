
import os
from typing import Any, Dict, List, Generator

from openai import OpenAI, APIError

from .base_client import BaseClient


class OpenRouterClient(BaseClient):
    """
    Client for interacting with the OpenRouter API, which provides access to a
    wide range of models through an OpenAI-compatible interface.
    """

    def __init__(self, api_key: str = None, model: str = "openrouter/auto"):
        """
        Initializes the OpenRouter client.

        Args:
            api_key: The OpenRouter API key. If not provided, it will be read from
                     the OPENROUTER_API_KEY environment variable.
            model: The model to use, e.g., "google/gemini-pro" or "openrouter/auto"
                   to let OpenRouter decide based on other parameters.
        """
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise ValueError("OpenRouter API key not provided. Please set the OPENROUTER_API_KEY environment variable.")

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.api_key,
        )
        self.model = model
        self._model_info = None

    def list_models(self) -> List[str]:
        """
        Lists the models available on the OpenRouter service.

        Returns:
            A list of model names (or IDs).
        """
        try:
            return [model.id for model in self.client.models.list().data]
        except APIError as e:
            print(f"Could not connect to OpenRouter. Check your API key and network. Error: {e}")
            raise e

    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the specified model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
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
        Retrieves metadata for the specified model from OpenRouter.
        """
        if self._model_info is None:
            try:
                # OpenRouter returns a list, even for a single model lookup
                model_data = self.client.models.retrieve(self.model)
                self._model_info = model_data.to_dict()
            except Exception:
                # Fallback for models that don't have detailed info returned
                self._model_info = {"id": self.model}
        return self._model_info

    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the OpenRouter API.
        """
        try:
            self.client.models.list()
            return {"status": "ok"}
        except APIError as e:
            if "authentication" in str(e).lower():
                return {"status": "error", "details": "Authentication failed. Check your OpenRouter API key."}
            return {"status": "error", "details": str(e)}
        except Exception as e:
            return {"status": "error", "details": str(e)}

    def embeddings(self, text: str, model: str = "openrouter/auto") -> List[float]:
        """
        Generates embeddings for the given text. OpenRouter will route this to a
        capable model.
        """
        response = self.client.embeddings.create(
            input=[text],
            model=model
        )
        return response.data[0].embedding

    def supports_streaming(self) -> bool:
        return True

    def supports_tools(self) -> bool:
        # Tool support is model-dependent on OpenRouter.
        # We can check the metadata for this model.
        meta = self.metadata()
        return meta.get('supports', {}).get('tools', False)

    def supports_json(self) -> bool:
        # JSON mode support is model-dependent.
        meta = self.metadata()
        return meta.get('supports', {}).get('json', False)

    def supports_images(self) -> bool:
        # Vision support is model-dependent.
        meta = self.metadata()
        return meta.get('supports', {}).get('vision', False)


if __name__ == '__main__':
    # Example usage:
    # Make sure to set the OPENROUTER_API_KEY environment variable.
    print("--- OpenRouterClient Example ---")
    try:
        # Using a popular and capable model available on OpenRouter
        # "openrouter/auto" is a good default that routes to the best model for the cost
        client = OpenRouterClient(model="google/gemini-flash")

        print(f"Health: {client.health()}")

        if client.health()['status'] == 'ok':
            # Listing all models can be very long, so we'll just check a few
            # all_models = client.list_models()
            # print(f"Found {len(all_models)} models on OpenRouter.")
            # print(f"Example models: {all_models[100:105]}") # Print a slice of models

            # metadata = client.metadata()
            # print(f"\\n--- Metadata for {client.model} ---")
            # print(f"  ID: {metadata.get('id')}")
            # print(f"  Context Length: {metadata.get('context_length')}")
            # print(f"  Pricing: {metadata.get('pricing')}")
            # print("--------------------")

            # prompt = "Explain the concept of zero-knowledge proofs in simple terms."
            # print(f"\\nChat response for '{prompt}':")
            # print(client.chat(prompt))

            # print("\\nStreaming response:")
            # for chunk in client.stream_chat("What are the main moons of Jupiter?"):
            #     print(chunk, end="", flush=True)
            # print()

            # try:
            #     # Use a dedicated embedding model if known, otherwise 'auto'
            #     embedding = client.embeddings("This is a test for embeddings.", model="text-embedding-ada-002")
            #     print(f"\\nEmbedding (first 5 dims): {embedding[:5]}")
            # except Exception as e:
            #     print(f"\\nCould not generate embeddings: {e}")

    except ValueError as e:
        print(f"\\nConfiguration Error: {e}")
    except APIError as e:
        print(f"\\nAPI Error: {e}")
    except Exception as e:
        print(f"\\nAn unexpected error occurred: {e}")
