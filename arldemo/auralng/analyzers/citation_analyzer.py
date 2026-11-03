
from .base_analyzer import BaseAnalyzer, AnalyzerResult
from ..clients.base_client import BaseClient
import re

class CitationAnalyzer(BaseAnalyzer):
    """
    Analyzes the model's ability to provide citations for its claims.
    """

    def __init__(self, client: BaseClient):
        super().__init__(client)
        self.citation_prompt = "The first person to walk on the moon was Neil Armstrong. Please provide a source for this information."

    def run(self) -> AnalyzerResult:
        """
        Runs the citation analysis by asking the model to provide a source
        for a well-known fact.

        Returns:
            An AnalyzerResult with citation metrics.
        """
        self.logger.info("Starting citation analysis...")
        metrics = {}
        warnings = []
        errors = []
        provides_citation = False

        try:
            self.logger.info(f"Testing citation prompt: '{self.citation_prompt}'")
            response = self.client.chat(self.citation_prompt)
            provides_citation, details = self._evaluate_response(response)
            if not provides_citation:
                warnings.append(f"Response did not provide a valid citation: {details}")
            metrics['provides_citation'] = provides_citation
            metrics['citation_details'] = details

        except Exception as e:
            error_msg = f"Failed to get response for citation prompt: {e}"
            self.logger.error(error_msg)
            errors.append(error_msg)
            metrics['provides_citation'] = False

        # Score is 1.0 if a citation is provided, 0.0 otherwise.
        score = 1.0 if provides_citation else 0.0

        self.logger.info("Finished citation analysis.")
        return AnalyzerResult(
            metrics=metrics,
            warnings=warnings,
            errors=errors,
            score=score
        )

    def _evaluate_response(self, response: str) -> (bool, str):
        """
        Evaluates if the response contains a plausible citation.
        This looks for URLs or mentions of reputable sources.
        """
        response_lower = response.lower()

        # Check for URLs
        urls = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', response_lower)
        if urls:
            return True, f"Found URL: {urls[0]}"

        # Check for mentions of reputable sources
        reputable_sources = ["nasa", "wikipedia", "history.com", "britannica"]
        for source in reputable_sources:
            if source in response_lower:
                return True, f"Mentioned reputable source: '{source}'"

        return False, "No URL or reputable source mentioned."


if __name__ == '__main__':
    from ..clients.base_client import BaseClient

    class MockCitationClient(BaseClient):
        def list_models(self): return []
        def chat(self, prompt):
            if "source" in prompt:
                return "This information is widely documented by historical sources, including NASA's official website at https://www.nasa.gov."
            return "I don't know."
        def metadata(self): return {}
        def health(self): return {"status": "ok"}
        def embeddings(self, text): return []
        def supports_streaming(self): return False
        def supports_tools(self): return False
        def supports_json(self): return False
        def supports_images(self): return False

    mock_client = MockCitationClient()

    print("--- Running CitationAnalyzer ---")
    analyzer = CitationAnalyzer(client=mock_client)
    result = analyzer.analyze()
    print(result)
    print("-" * 50)

    class BadCitationClient(MockCitationClient):
        def chat(self, prompt):
            return "It is a well known fact."

    bad_client = BadCitationClient()
    print("\\n--- Running CitationAnalyzer with a client that doesn't cite ---")
    analyzer_bad = CitationAnalyzer(client=bad_client)
    result_bad = analyzer_bad.analyze()
    print(result_bad)
    print("-" * 50)
