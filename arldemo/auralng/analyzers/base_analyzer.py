
import time
import json
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, asdict, field
import logging

# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

@dataclass
class AnalyzerResult:
    """
    A standard structure for returning results from any analyzer.
    """
    metrics: Dict[str, Any] = field(default_factory=dict)
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    score: Optional[float] = None
    confidence: Optional[float] = None
    execution_time: float = 0.0

class BaseAnalyzer(ABC):
    """
    Abstract base class for all analyzers.
    Provides common functionality like timing, logging, error handling,
    and a standardized result format.
    """

    def __init__(self, client):
        """
        Initializes the BaseAnalyzer.

        Args:
            client: An instance of a client from the `clients` module.
        """
        self.client = client
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def run(self, *args, **kwargs) -> AnalyzerResult:
        """
        The main entry point for the analyzer. Subclasses must implement this.
        """
        pass

    def analyze(self, *args, **kwargs) -> Dict[str, Any]:
        """
        A wrapper around the 'run' method to handle timing, error handling,
        and result formatting.
        """
        start_time = time.perf_counter()
        result = AnalyzerResult()

        try:
            result = self.run(*args, **kwargs)
        except Exception as e:
            self.logger.error(f"An unexpected error occurred during analysis: {e}", exc_info=True)
            result.errors.append(f"Runtime error in {self.__class__.__name__}: {e}")

        end_time = time.perf_counter()
        result.execution_time = round(end_time - start_time, 4)

        # Ensure the result is always an AnalyzerResult instance
        if not isinstance(result, AnalyzerResult):
             self.logger.warning(f"Analyzer {self.__class__.__name__} did not return an AnalyzerResult instance.")
             # Attempt to wrap it if it's a dict, otherwise create a new one with an error
             if isinstance(result, dict):
                 result = AnalyzerResult(**result)
             else:
                 result = AnalyzerResult(errors=[f"Invalid return type from {self.__class__.__name__}"])


        return self.to_dict(result)

    def to_dict(self, result: AnalyzerResult) -> Dict[str, Any]:
        """
        Converts the AnalyzerResult dataclass to a dictionary.
        """
        return asdict(result)

    def to_json(self, result: AnalyzerResult) -> str:
        """
        Converts the AnalyzerResult to a JSON string.
        """
        return json.dumps(self.to_dict(result), indent=4)


if __name__ == '__main__':
    # This is a dummy client and analyzer for demonstration purposes.

    class MockClient:
        def chat(self, prompt):
            return "This is a mock response."

    class MockAnalyzer(BaseAnalyzer):
        def run(self, text_to_analyze: str) -> AnalyzerResult:
            self.logger.info(f"Analyzing text: '{text_to_analyze}'")
            if not text_to_analyze:
                result = AnalyzerResult(errors=["Input text cannot be empty."])
                return result

            # Simulate analysis
            time.sleep(0.1)
            score = len(text_to_analyze) / 100
            confidence = 0.9

            metrics = {
                "text_length": len(text_to_analyze),
                "word_count": len(text_to_analyze.split())
            }
            warnings = []
            if len(text_to_analyze) < 10:
                warnings.append("Input text is very short.")

            return AnalyzerResult(
                metrics=metrics,
                warnings=warnings,
                score=score,
                confidence=confidence
            )

    # --- Example Usage ---
    mock_client = MockClient()
    mock_analyzer = MockAnalyzer(client=mock_client)

    # Run the analysis
    analysis_result_dict = mock_analyzer.analyze("This is a test.")
    print("--- Analysis Result (Dictionary) ---")
    print(analysis_result_dict)

    # You can also get the result as a JSON string
    # First, get the dataclass object
    result_obj = mock_analyzer.run("This is another test with more words.")
    # Then convert to JSON
    analysis_result_json = mock_analyzer.to_json(result_obj)
    print("\\n--- Analysis Result (JSON) ---")
    print(analysis_result_json)

    # Example with an error
    error_result = mock_analyzer.analyze("")
    print("\\n--- Error Result ---")
    print(error_result)
