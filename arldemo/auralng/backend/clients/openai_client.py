
import os
from typing import Any, Dict, List, Generator
import openai
from openai import OpenAI
from .base_client import BaseClient

class OpenAIClient(BaseClient):
    """
    Client for interacting with the OpenAI API.
    """

    def __init__(self, api_key: str = None, model: str = "gpt-3.5-turbo"):
        """
        Initializes the OpenAI client.

        Args:
            api_key: The OpenAI API key. If not provided, it will be read from
                     the OPENAI_API_KEY environment variable.
            model: The default model to use for chat completions.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not provided. Please set the OPENAI_API_KEY environment variable.")
        self.client = OpenAI(api_key=self.api_key)
        self.model = model

    def list_models(self) -> List[str]:
        """
        Lists the available models from OpenAI.

        Returns:
            A list of model names.
        """
        return [model.id for model in self.client.models.list()]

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
            messages=[{"role": "user", "content": prompt}]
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
            stream=True
        )
        for chunk in stream:
            if chunk.choices[0].delta.content is not None:
                yield chunk.choices[0].delta.content

    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata for the specified model.

        Returns:
            A dictionary containing model metadata.
        """
        model_info = self.client.models.retrieve(self.model)
        return model_info.to_dict()

    def health(self) -> Dict[str, Any]:
        """
        Checks the health of the OpenAI API.

        Returns:
            A dictionary with health status information.
        """
        try:
            self.client.models.list()
            return {"status": "ok"}
        except Exception as e:
            return {"status": "error", "details": str(e)}

    def embeddings(self, text: str, model: str = "text-embedding-ada-002") -> List[float]:
        """
        Generates embeddings for the given text.

        Args:
            text: The text to embed.
            model: The model to use for generating embeddings.

        Returns:
            A list of floating-point numbers representing the embedding.
        """
        response = self.client.embeddings.create(
            input=text,
            model=model
        )
        return response.data[0].embedding

    def supports_streaming(self) -> bool:
        """
        Checks if the model supports streaming responses.
        """
        return True

    def supports_tools(self) -> bool:
        """
        Checks if the model supports tools or function calling.
        """
        # Most modern OpenAI models support tools.
        return "gpt-3.5-turbo" in self.model or "gpt-4" in self.model

    def supports_json(self) -> bool:
        """
        Checks if the model can output in JSON format.
        """
        # Supported in newer models
        return "gpt-3.5-turbo-1106" in self.model or "gpt-4-1106-preview" in self.model

    def supports_images(self) -> bool:
        """
        Checks if the model supports image inputs.
        """
        return "vision" in self.model

if __name__ == '__main__':
    # Example usage:
    # Make sure to set the OPENAI_API_KEY environment variable
    try:
        client = OpenAIClient(model="gpt-4")
        print("Models:", client.list_models()[:5])
        # metadata = client.metadata()
        # print("Metadata for gpt-4:", metadata)
        print("Health:", client.health())
        # prompt = "Hello, who are you?"
        # print(f"Chat response for '{prompt}':", client.chat(prompt))
        # text_to_embed = "This is a test for embeddings."
        # print(f"Embeddings for '{text_to_embed}':", client.embeddings(text_to_embed)[:5])
        print("Supports Streaming:", client.supports_streaming())
        print("Supports Tools:", client.supports_tools())
        print("Supports JSON:", client.supports_json())
        print("Supports Images:", client.supports_images())

        # Example of streaming
        # print("\\nStreaming response:")
        # for chunk in client.stream_chat("Tell me a short story about a robot."):
        #     print(chunk, end="")
        # print()

    except ValueError as e:
        print(e)
    except openai.APIError as e:
        print(f"OpenAI API Error: {e}")

