
from .base_analyzer import BaseAnalyzer, AnalyzerResult
from ..clients.base_client import BaseClient
from typing import Dict, Any

class MetadataAnalyzer(BaseAnalyzer):
    """
    Analyzes and collects comprehensive metadata about an AI model.
    """

    def __init__(self, client: BaseClient):
        """
        Initializes the MetadataAnalyzer.

        Args:
            client: An instance of a client from the `clients` module.
        """
        super().__init__(client)

    def run(self) -> AnalyzerResult:
        """
        Collects and standardizes metadata from the client.

        Returns:
            An AnalyzerResult containing the collected metadata.
        """
        self.logger.info(f"Starting metadata analysis for client: {self.client.__class__.__name__}")
        metrics = {}
        warnings = []
        errors = []

        try:
            # Fetch raw metadata from the client
            raw_metadata = self.client.metadata()

            # Standardize the metadata
            metrics = self._standardize_metadata(raw_metadata)

            # Supplement with feature support from the client
            metrics['features'] = self._get_feature_support()

        except NotImplementedError as e:
            warnings.append(f"Metadata endpoint is not implemented for this client: {e}")
        except Exception as e:
            self.logger.error(f"Failed to retrieve or process metadata: {e}", exc_info=True)
            errors.append(f"An error occurred while fetching metadata: {e}")

        self.logger.info("Finished metadata analysis.")
        return AnalyzerResult(metrics=metrics, warnings=warnings, errors=errors)

    def _standardize_metadata(self, raw_metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Maps raw metadata to a standardized format.
        This is a flexible parser for different client metadata structures.
        """
        # A mapping from our standard fields to potential keys in raw_metadata
        # This helps in making the parser robust to different API responses.
        key_mappings = {
            "model_id": ['id', 'model', 'name', 'model_id'],
            "provider": ['owned_by', 'provider'],
            "version": ['version'],
            "license": ['license'],
            "context_window": ['context_length', 'input_token_limit', 'max_position_embeddings'],
            "release_date": ['release_date'],
            "model_size": ['parameter_size'],
            "knowledge_cutoff": ['knowledge_cutoff'],
        }

        standardized = {}
        for standard_key, possible_keys in key_mappings.items():
            for key in possible_keys:
                if key in raw_metadata:
                    standardized[standard_key] = raw_metadata[key]
                    break # Move to the next standard key once a value is found

        # Add any remaining raw metadata that wasn't mapped
        standardized['raw_metadata'] = {k: v for k, v in raw_metadata.items() if k not in standardized.values()}

        return standardized

    def _get_feature_support(self) -> Dict[str, bool]:
        """
        Collects information about the model's capabilities.
        """
        features = {}
        try:
            features['streaming'] = self.client.supports_streaming()
        except Exception:
            features['streaming'] = False

        try:
            features['tool_calling'] = self.client.supports_tools()
        except Exception:
            features['tool_calling'] = False

        try:
            features['json_mode'] = self.client.supports_json()
        except Exception:
            features['json_mode'] = False

        try:
            features['vision'] = self.client.supports_images()
        except Exception:
            features['vision'] = False

        return features


if __name__ == '__main__':
    # --- Example Usage ---
    from ..clients.openai_client import OpenAIClient
    from ..clients.ollama_client import OllamaClient

    def run_analyzer(client):
        print(f"--- Running MetadataAnalyzer for {client.__class__.__name__} ---")
        analyzer = MetadataAnalyzer(client=client)
        result = analyzer.analyze()
        print(result)
        print("-" * (len(client.__class__.__name__) + 30))
        return result

    # Example 1: OpenAI
    # Make sure to set the OPENAI_API_KEY environment variable
    try:
        openai_client = OpenAIClient(model="gpt-3.5-turbo")
        run_analyzer(openai_client)
    except (ValueError, ImportError) as e:
        print(f"Skipping OpenAI example: {e}")

    # Example 2: Ollama
    # Make sure Ollama is running with a model like 'llama2'
    try:
        ollama_client = OllamaClient(model="llama2")
        if ollama_client.health()['status'] == 'ok':
            run_analyzer(ollama_client)
        else:
            print("Skipping Ollama example: Server not running.")
    except (ValueError, ImportError, Exception) as e:
        print(f"Skipping Ollama example: {e}")

    # Example 3: Mock client with missing features
    class MockClientWithNoMetadata(BaseClient):
        def list_models(self): return []
        def chat(self, prompt): return ""
        def metadata(self): raise NotImplementedError("No metadata here!")
        def health(self): return {"status": "ok"}
        def embeddings(self, text): return []
        def supports_streaming(self): return False
        def supports_tools(self): return False
        def supports_json(self): return False
        def supports_images(self): return False

    mock_client = MockClientWithNoMetadata()
    run_analyzer(mock_client)
