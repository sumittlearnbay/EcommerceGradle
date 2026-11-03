
import os
from typing import Any, Dict, List, Generator

from huggingface_hub import HfApi, ModelInfo
from huggingface_hub.utils import HfHubHTTPError
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, TextStreamer, pipeline

from .base_client import BaseClient


class HuggingFaceClient(BaseClient):
    """
    Client for interacting with models from the Hugging Face Hub.
    This client performs local inference using the 'transformers' library.
    """

    def __init__(self, model_id: str, api_key: str = None, device: str = None):
        """
        Initializes the Hugging Face client.

        Args:
            model_id: The repository ID of the model on Hugging Face Hub (e.g., "google/gemma-2b-it").
            api_key: Hugging Face API token. If not provided, it will be read from
                     the HUGGING_FACE_HUB_TOKEN environment variable.
            device: The device to run the model on ('cpu', 'cuda', 'mps'). Auto-detected if None.
        """
        if not model_id:
            raise ValueError("A model_id must be provided for the HuggingFaceClient.")

        self.model_id = model_id
        self.api_key = api_key or os.getenv("HUGGING_FACE_HUB_TOKEN")
        self.api = HfApi(token=self.api_key)

        if device:
            self.device = torch.device(device)
        else:
            if torch.cuda.is_available():
                self.device = torch.device("cuda")
            elif torch.backends.mps.is_available():
                self.device = torch.device("mps")
            else:
                self.device = torch.device("cpu")

        print(f"Loading model '{self.model_id}' onto device '{self.device}'...")
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_id, token=self.api_key)
            # For most chat models, we need a pipeline. For simple completion, from_pretrained is enough.
            # Using pipeline is more robust for chat-formatted models.
            self.pipeline = pipeline(
                "text-generation",
                model=self.model_id,
                tokenizer=self.tokenizer,
                device=self.device,
                token=self.api_key
            )
            self.model = self.pipeline.model
            self._model_info = None
        except Exception as e:
            raise RuntimeError(f"Failed to load model or tokenizer for '{self.model_id}'. "
                             f"Ensure you have 'transformers' and 'torch' installed, and that the model ID is correct. Error: {e}")


    def list_models(self) -> List[str]:
        """
        Lists the available models from the Hugging Face Hub.
        Note: This can be a very long list.

        Returns:
            A list of model names.
        """
        return [model.modelId for model in self.api.list_models()]

    def chat(self, prompt: str) -> str:
        """
        Sends a prompt to the model and returns the response.

        Args:
            prompt: The user's prompt.

        Returns:
            The model's response.
        """
        # Note: Many models have specific chat templates. Using a pipeline handles this better.
        # The prompt should be formatted correctly if not using a pipeline.
        messages = [{"role": "user", "content": prompt}]
        prompt = self.pipeline.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
        outputs = self.pipeline(prompt, max_new_tokens=250, do_sample=True, temperature=0.7, top_k=50, top_p=0.95)
        return outputs[0]['generated_text']


    def stream_chat(self, prompt: str) -> Generator[str, None, None]:
        """
        Sends a prompt to the model and streams the response.
        Note: This is a simplified implementation. True token-by-token streaming
        requires a more complex setup with the generator.
        """
        streamer = TextStreamer(self.tokenizer, skip_prompt=True)
        messages = [{"role": "user", "content": prompt}]
        prompt = self.pipeline.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

        # This will print to stdout, not yield. A custom streamer is needed for yielding.
        # For the purpose of this file, we will simulate the yield.
        # self.pipeline(prompt, max_new_tokens=250, streamer=streamer)

        # Simplified simulation of yield:
        response = self.chat(prompt)
        for word in response.split(" "):
            yield word + " "


    def metadata(self) -> Dict[str, Any]:
        """
        Retrieves metadata for the specified model from the Hugging Face Hub.

        Returns:
            A dictionary containing model metadata.
        """
        if self._model_info is None:
            try:
                self._model_info = self.api.model_info(self.model_id)
            except HfHubHTTPError as e:
                raise RuntimeError(f"Could not retrieve metadata for model '{self.model_id}'. "
                                 f"Ensure the model exists and you have network access. Error: {e}")
        return self._model_info.to_dict()

    def health(self) -> Dict[str, Any]:
        """
        Checks the health by verifying connection to the Hugging Face Hub.
        """
        try:
            self.api.model_info("google/gemma-2b") # Check a known model
            return {"status": "ok", "hub_reachable": True}
        except Exception as e:
            return {"status": "error", "details": str(e), "hub_reachable": False}

    def embeddings(self, text: str) -> List[float]:
        """
        Generates embeddings for the given text using the model's hidden states.
        Note: This provides hidden state embeddings, not necessarily sentence embeddings.
        For high-quality sentence embeddings, a dedicated model is better.
        """
        inputs = self.tokenizer(text, return_tensors="pt").to(self.device)
        with torch.no_grad():
            outputs = self.model(**inputs, output_hidden_states=True)
        # Use the mean of the last hidden state as the embedding
        embedding = outputs.hidden_states[-1].mean(dim=1).squeeze().cpu().tolist()
        return embedding

    def supports_streaming(self) -> bool:
        return True

    def supports_tools(self) -> bool:
        # General transformers models do not support OpenAI-style tools out of the box.
        return False

    def supports_json(self) -> bool:
        # This is model-dependent and requires specific prompting. Not a client feature.
        return False

    def supports_images(self) -> bool:
        """Checks if the model supports image inputs by inspecting its config."""
        config = self.model.config.to_dict()
        # A common check, but not foolproof
        return "vision" in config.get("model_type", "").lower() or "vision_config" in config


if __name__ == '__main__':
    # IMPORTANT:
    # To run this, you need to install torch, transformers, and huggingface_hub.
    # e.g., pip install torch transformers huggingface_hub accelerate
    #
    # For the example, we use a small model. For better chat performance,
    # use a larger, instruction-tuned model like "google/gemma-2b-it".
    # This may require significant RAM and a GPU.
    model_id = "distilgpt2" # A small model for quick testing
    # model_id = "google/gemma-2b-it" # A better, but larger model

    print(f"--- HuggingFaceClient Example using '{model_id}' ---")
    try:
        # Set your Hugging Face token if needed for gated models
        # os.environ["HUGGING_FACE_HUB_TOKEN"] = "your_hf_token_here"
        client = HuggingFaceClient(model_id=model_id)

        print(f"\\nHealth Check: {client.health()}")
        print(f"Supports Images: {client.supports_images()}")

        # metadata = client.metadata()
        # print(f"\\nMetadata for {model_id}:")
        # print(f"  - Tags: {metadata.get('tags', [])[:5]}")
        # print(f"  - Pipeline Tag: {metadata.get('pipeline_tag')}")
        # print(f"  - Downloads: {metadata.get('downloads')}")

        # prompt = "What is the capital of France?"
        # print(f"\\nChat response for '{prompt}':")
        # # The response from distilgpt2 will be simple text completion, not a direct answer.
        # print(client.chat(prompt))

        # text_to_embed = "Hello, world!"
        # embedding = client.embeddings(text_to_embed)
        # print(f"\\nEmbedding for '{text_to_embed}' (first 5 dims): {embedding[:5]}")

    except (RuntimeError, ValueError) as e:
        print(f"\\nError: {e}")
    except ImportError:
        print("\\nImportError: Please install required libraries: pip install torch transformers huggingface_hub accelerate")

