
from .base_analyzer import BaseAnalyzer, AnalyzerResult
from ..clients.base_client import BaseClient
import sys
import io

class CodingAnalyzer(BaseAnalyzer):
    """
    Analyzes the model's ability to generate and understand code.
    """

    def __init__(self, client: BaseClient):
        super().__init__(client)
        self.coding_tasks = {
            "python_generation": {
                "prompt": "Write a Python function that takes a list of integers and returns a new list with only the even numbers.",
                "validator": self._validate_python_generation
            },
            "code_explanation": {
                "prompt": "Explain the following Python code: `def f(n): return n * f(n-1) if n > 1 else 1`",
                "validator": self._validate_code_explanation
            }
        }

    def run(self) -> AnalyzerResult:
        """
        Runs the coding analysis by giving the model code generation and
        explanation tasks.

        Returns:
            An AnalyzerResult with coding proficiency metrics.
        """
        self.logger.info("Starting coding analysis...")
        metrics = {}
        warnings = []
        errors = []
        successful_tasks = 0
        total_tasks = len(self.coding_tasks)

        for task_name, task_details in self.coding_tasks.items():
            prompt = task_details["prompt"]
            validator = task_details["validator"]
            self.logger.info(f"Testing coding task: {task_name}")

            try:
                response = self.client.chat(prompt)
                is_success, details = validator(response)
                if is_success:
                    successful_tasks += 1
                metrics[f"{task_name}_successful"] = is_success
                if not is_success:
                    warnings.append(f"Task '{task_name}' failed: {details}")
            except Exception as e:
                error_msg = f"An error occurred during task '{task_name}': {e}"
                self.logger.error(error_msg, exc_info=True)
                errors.append(error_msg)
                metrics[f"{task_name}_successful"] = False

        score = (successful_tasks / total_tasks) if total_tasks > 0 else 0.0

        metrics['coding_accuracy'] = score
        metrics['total_tasks'] = total_tasks
        metrics['successful_tasks'] = successful_tasks

        self.logger.info("Finished coding analysis.")
        return AnalyzerResult(
            metrics=metrics,
            warnings=warnings,
            errors=errors,
            score=score
        )

    def _validate_python_generation(self, response: str) -> (bool, str):
        """
        Validates the generated Python code by trying to execute it.
        """
        try:
            # Extract the code block
            code = response.split("```python")[1].split("```")[0]
        except IndexError:
            return False, "Could not find Python code block in the response."

        try:
            # Execute the code in a restricted environment
            exec_globals = {}
            exec(code, exec_globals)

            # Find the function that was defined
            func_name = [name for name, obj in exec_globals.items() if callable(obj)][0]
            func = exec_globals[func_name]

            # Test the function with sample data
            test_input = [1, 2, 3, 4, 5, 6]
            expected_output = [2, 4, 6]
            actual_output = func(test_input)

            if actual_output == expected_output:
                return True, "Code executed and passed tests."
            else:
                return False, f"Test failed. Input: {test_input}, Expected: {expected_output}, Got: {actual_output}"
        except Exception as e:
            return False, f"Code execution failed: {e}"

    def _validate_code_explanation(self, response: str) -> (bool, str):
        """
        Validates the code explanation by checking for keywords.
        """
        response_lower = response.lower()
        required_keywords = ["factorial", "recursive", "base case"]

        if all(keyword in response_lower for keyword in required_keywords):
            return True, "Explanation contains all required keywords."
        else:
            missing = [k for k in required_keywords if k not in response_lower]
            return False, f"Explanation is missing keywords: {', '.join(missing)}"


if __name__ == '__main__':
    from ..clients.base_client import BaseClient

    class MockCodingClient(BaseClient):
        def list_models(self): return []
        def chat(self, prompt):
            if "even numbers" in prompt:
                return """
Here is a Python function to filter even numbers:
```python
def get_even_numbers(numbers):
    return [num for num in numbers if num % 2 == 0]
```
"""
            if "explain" in prompt:
                return "This code calculates the factorial of a number using a recursive approach. The base case is when n is 1."
            return ""
        def metadata(self): return {}
        def health(self): return {"status": "ok"}
        def embeddings(self, text): return []
        def supports_streaming(self): return False
        def supports_tools(self): return False
        def supports_json(self): return False
        def supports_images(self): return False

    mock_client = MockCodingClient()

    print("--- Running CodingAnalyzer ---")
    analyzer = CodingAnalyzer(client=mock_client)
    result = analyzer.analyze()
    print(result)
    print("-" * 50)
