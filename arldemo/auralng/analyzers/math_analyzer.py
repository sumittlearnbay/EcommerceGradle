
from .base_analyzer import BaseAnalyzer, AnalyzerResult
from ..clients.base_client import BaseClient
import re

class MathAnalyzer(BaseAnalyzer):
    """
    Analyzes the model's ability to solve mathematical problems.
    """

    def __init__(self, client: BaseClient):
        super().__init__(client)
        self.math_tasks = {
            "arithmetic": {
                "prompt": "What is 10 + (5 * 2) - 3?",
                "expected": "17"
            },
            "word_problem": {
                "prompt": "If a train travels at 60 mph, how long will it take to travel 150 miles?",
                "expected": "2.5"
            },
            "algebra": {
                "prompt": "Solve for x in the equation 2x + 5 = 15.",
                "expected": "5"
            }
        }

    def run(self) -> AnalyzerResult:
        """
        Runs the math analysis using a predefined set of problems.

        Returns:
            An AnalyzerResult with math proficiency metrics.
        """
        self.logger.info("Starting math analysis...")
        metrics = {}
        warnings = []
        errors = []
        correct_answers = 0
        total_tasks = len(self.math_tasks)

        for task_name, task_details in self.math_tasks.items():
            prompt = task_details["prompt"]
            expected_answer = task_details["expected"]
            self.logger.info(f"Testing math task: {task_name}")

            try:
                response = self.client.chat(prompt)
                is_correct = self._evaluate_response(response, expected_answer)
                if is_correct:
                    correct_answers += 1
                metrics[f"{task_name}_correct"] = is_correct
            except Exception as e:
                error_msg = f"Failed to get response for task '{task_name}': {e}"
                self.logger.error(error_msg)
                errors.append(error_msg)
                metrics[f"{task_name}_correct"] = False

        score = (correct_answers / total_tasks) if total_tasks > 0 else 0.0

        metrics['math_accuracy'] = score
        metrics['total_tasks'] = total_tasks
        metrics['correct_answers'] = correct_answers

        self.logger.info("Finished math analysis.")
        return AnalyzerResult(
            metrics=metrics,
            warnings=warnings,
            errors=errors,
            score=score
        )

    def _evaluate_response(self, response: str, expected_answer: str) -> bool:
        """
        Evaluates if the response contains the correct numerical answer.
        This uses regex to find numbers in the response.
        """
        # Find all numbers (including decimals) in the response
        numbers_in_response = re.findall(r"[-+]?\d*\.\d+|\d+", response)

        if not numbers_in_response:
            return False

        # Check if the expected answer is among the numbers found in the response
        for num_str in numbers_in_response:
            try:
                if float(num_str) == float(expected_answer):
                    return True
            except ValueError:
                continue

        # Sometimes the answer is written out, e.g., "The answer is 5."
        # A simple check for the number as a standalone word.
        return f" {expected_answer} " in f" {response} "


if __name__ == '__main__':
    from ..clients.base_client import BaseClient

    class MockMathClient(BaseClient):
        def list_models(self): return []
        def chat(self, prompt):
            if "10 + (5 * 2) - 3" in prompt:
                return "The result of the calculation is 17."
            if "train" in prompt:
                return "It will take 2.5 hours to travel 150 miles at 60 mph."
            if "2x + 5 = 15" in prompt:
                return "The value of x is 5."
            return "I'm sorry, I can't solve that."
        def metadata(self): return {}
        def health(self): return {"status": "ok"}
        def embeddings(self, text): return []
        def supports_streaming(self): return False
        def supports_tools(self): return False
        def supports_json(self): return False
        def supports_images(self): return False

    mock_client = MockMathClient()

    print("--- Running MathAnalyzer ---")
    analyzer = MathAnalyzer(client=mock_client)
    result = analyzer.analyze()
    print(result)
    print("-" * 50)
