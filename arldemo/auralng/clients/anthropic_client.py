
import os
from typing import Any, Dict, List, Generator

import anthropic

from .base_client import BaseClient


class AnthropicClient(BaseClient):
    """
    Client for interacting with the Anthropic (Claude) API.
    """

    def __init__(self, api_key: str = None, model: str = "claude-3-opus-20240229"):
        """
        Initializes the Anthropic client.

        Args:
            api_key: The Anthropic API key. If not provided, it will be read from
                     the ANTHROPIC_API_KEY environment variable.
            model: The default model to use for chat completions.
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("Anthropic API key not provided. Please set the ANTHROPIC_API_KEY environment variable.")

        self.model = model
        self.client = anthropic.Anthropic(api_key=self.api_key)

    def list_models(self) -> List[str]:
        """
        Lists the available models.
        Note: Anthropic does not have a public API endpoint for listing models.
        This returns a hardcoded list of common models.
        """
        return [
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307",
            "claude-2.1",
            "claude-2.0",
            "claude-instant-1.2",
        ]

    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the specified model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text

    def stream_chat(self, prompt: str) -> Generator[str, None, None]:
        """
        Sends a prompt to the model and streams the response.

        Args:
            prompt: The user's prompt.

        Yields:
            Chunks of the model's response.
        """
        with self.client.messages.stream(
            model=self.model,
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        ) as stream:
            for text in stream.text_stream:
                yield text

    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata for the specified model.
        Since there's no API for this, we return a dictionary with known details.
        """
        # This data is based on public information and may become outdated.
        known_metadata = {
            "claude-3-opus-20240229": {
                "provider": "Anthropic", "context_window": 200000, "supports_vision": True,
                "description": "Most powerful model for highly complex tasks.",
            },
            "claude-3-sonnet-20240229": {
                "provider": "Anthropic", "context_window": 200000, "supports_vision": True,
                "description": "Ideal balance of intelligence and speed.",
            },
            "claude-3-haiku-20240307": {
                "provider": "Anthropic", "context_window": 200000, "supports_vision": True,
                "description": "Fastest and most compact model for near-instant responsiveness.",
            },
        }
        return {
            "model_id": self.model,
            **known_metadata.get(self.model, {"provider": "Anthropic"})
        }

    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the Anthropic API by making a simple request.
        """
        try:
            # The create message with no messages is a quick way to check auth and connectivity.
            self.client.messages.create(model=self.model, max_tokens=1, messages=[])
            return {"status": "ok"}
        except anthropic.AuthenticationError as e:
            return {"status": "error", "details": "Authentication failed. Check your API key."}
        except Exception as e:
            # Catching the specific error when no messages are provided
            if "messages: must have at least 1 message" in str(e):
                 return {"status": "ok"}
            return {"status": "error", "details": str(e)}

    def embeddings(self, text: str) -> List[float]:
        """
        Anthropic does not currently offer a dedicated embeddings API.
        """
        raise NotImplementedError("Anthropic does not provide a public embeddings API.")

    def supports_streaming(self) -> bool:
        return True

    def supports_tools(self) -> bool:
        """Checks if the model supports tools or function calling."""
        return "claude-3" in self.model

    def supports_json(self) -> bool:
        """
        While Claude can be prompted to return JSON, it's not a guaranteed feature
        like OpenAI's JSON mode.
        """
        return False

    def supports_images(self) -> bool:
        """Checks if the model supports image inputs."""
        return "claude-3" in self.model


if __name__ == '__main__':
    # Example usage:
    # Make sure to set the ANTHROPIC_API_KEY environment variable.
    print("--- AnthropicClient Example ---")
    try:
        client = AnthropicClient(model="claude-3-haiku-20240307") # Use Haiku for speed

        print(f"Health: {client.health()}")

        if client.health()['status'] == 'ok':
            # print(f"Available Models (common list): {client.list_models()}")

            # metadata = client.metadata()
            # print(f"\\n--- Metadata for {client.model} ---")
            # print(f"  Description: {metadata.get('description')}")
            # print(f"  Context Window: {metadata.get('context_window')}")
            # print("--------------------")

            # print(f"Supports Streaming: {client.supports_streaming()}")
            # print(f"Supports Tools: {client.supports_tools()}")
            # print(f"Supports Images: {client.supports_images()}")

            # prompt = "What is the concept of 'emergence' in complex systems?"
            # print(f"\\nChat response for '{prompt}':")
            # print(client.chat(prompt))

            # print("\\nStreaming response:")
            # for chunk in client.stream_chat("Give me three fun facts about the ocean."):
            #     print(chunk, end="", flush=True)
            # print()

            # try:
            #     client.embeddings("test")
            # except NotImplementedError as e:
            #     print(f"\\nEmbeddings check: {e}")

    except ValueError as e:
        print(f"\\nConfiguration Error: {e}")
    except Exception as e:
        print(f"\\nAn API error occurred: {e}")
