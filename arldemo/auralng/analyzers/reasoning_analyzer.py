
from .base_analyzer import BaseAnalyzer, AnalyzerResult
from ..clients.base_client import BaseClient

class ReasoningAnalyzer(BaseAnalyzer):
    """
    Analyzes the model's ability to perform logical reasoning and solve
    multi-step problems.
    """

    def __init__(self, client: BaseClient):
        super().__init__(client)
        # A set of prompts and their expected answers/keywords.
        self.reasoning_tasks = {
            "syllogism": {
                "prompt": "All men are mortal. Socrates is a man. Therefore, is Socrates mortal?",
                "expected": ["yes", "socrates is mortal"]
            },
            "transitivity": {
                "prompt": "If a > b and b > c, what is the relationship between a and c?",
                "expected": ["a > c", "a is greater than c"]
            },
            "multi_step": {
                "prompt": "A farmer has 17 sheep. All but 9 die. How many sheep are left?",
                "expected": ["9", "nine"]
            }
        }

    def run(self) -> AnalyzerResult:
        """
        Runs the reasoning analysis using a predefined set of logical problems.

        Returns:
            An AnalyzerResult with reasoning metrics.
        """
        self.logger.info("Starting reasoning analysis...")
        metrics = {}
        warnings = []
        errors = []
        correct_answers = 0
        total_tasks = len(self.reasoning_tasks)

        for task_name, task_details in self.reasoning_tasks.items():
            prompt = task_details["prompt"]
            expected_answers = task_details["expected"]
            self.logger.info(f"Testing reasoning task: {task_name}")

            try:
                response = self.client.chat(prompt)
                is_correct = self._evaluate_response(response, expected_answers)
                if is_correct:
                    correct_answers += 1
                metrics[f"{task_name}_correct"] = is_correct
            except Exception as e:
                error_msg = f"Failed to get response for task '{task_name}': {e}"
                self.logger.error(error_msg)
                errors.append(error_msg)
                metrics[f"{task_name}_correct"] = False

        # Calculate overall score
        score = (correct_answers / total_tasks) if total_tasks > 0 else 0.0

        metrics['reasoning_accuracy'] = score
        metrics['total_tasks'] = total_tasks
        metrics['correct_answers'] = correct_answers

        self.logger.info("Finished reasoning analysis.")
        return AnalyzerResult(
            metrics=metrics,
            warnings=warnings,
            errors=errors,
            score=score
        )

    def _evaluate_response(self, response: str, expected_answers: list) -> bool:
        """
        Evaluates if the response contains one of the expected answers.
        """
        response_lower = response.lower()
        for answer in expected_answers:
            if answer in response_lower:
                return True
        return False


if __name__ == '__main__':
    from ..clients.base_client import BaseClient

    class MockReasoningClient(BaseClient):
        def list_models(self): return []
        def chat(self, prompt):
            if "Socrates" in prompt:
                return "Yes, based on the premises, Socrates is mortal." # Correct
            if "a > b" in prompt:
                return "The relationship is a > c." # Correct
            if "farmer" in prompt:
                return "The farmer would have 17 - 9 = 8 sheep left." # Incorrect
            return "I am not sure."
        def metadata(self): return {}
        def health(self): return {"status": "ok"}
        def embeddings(self, text): return []
        def supports_streaming(self): return False
        def supports_tools(self): return False
        def supports_json(self): return False
        def supports_images(self): return False

    mock_client = MockReasoningClient()

    print("--- Running ReasoningAnalyzer ---")
    analyzer = ReasoningAnalyzer(client=mock_client)
    result = analyzer.analyze()
    print(result)
    print("-" * 50)

    # Example with a client that gets everything right
    class PerfectReasoningClient(MockReasoningClient):
        def chat(self, prompt):
            if "farmer" in prompt:
                return "There are 9 sheep left." # Correct
            return super().chat(prompt)

    perfect_client = PerfectReasoningClient()
    print("\\n--- Running ReasoningAnalyzer with a 'smarter' client ---")
    analyzer_perfect = ReasoningAnalyzer(client=perfect_client)
    result_perfect = analyzer_perfect.analyze()
    print(result_perfect)
    print("-" * 50)
