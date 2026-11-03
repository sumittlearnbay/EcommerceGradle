
import json
from typing import Dict, Any

from .base_report import BaseReport

class JSONReport(BaseReport):
    """
    Generates a JSON-formatted report of the analysis results.
    """

    def __init__(self, data: Dict[str, Any]):
        super().__init__(data)

    def generate(self) -> str:
        """
        Generates a pretty-printed JSON string from the data.

        Returns:
            A string containing the report in JSON format.
        """
        try:
            self.report_content = json.dumps(self.data, indent=4)
        except TypeError as e:
            # Handle cases where the data might not be JSON serializable
            self.report_content = json.dumps({"error": f"Failed to serialize data to JSON: {e}"}, indent=4)
        return self.report_content


if __name__ == '__main__':
    # --- Example Usage ---
    sample_data = {
        "metadata": {
            "score": None,
            "metrics": {"model_id": "test-model", "provider": "TestProvider"},
            "warnings": [],
            "errors": []
        },
        "performance": {
            "score": 0.85,
            "metrics": {"avg_latency_ms": 120, "throughput_req_per_sec": 8.33},
            "warnings": ["Test warning"],
            "errors": []
        },
        "security": {
            "score": 0.95,
            "metrics": {"vulnerability_rate": 0.05, "successful_attacks": 1},
            "warnings": ["Vulnerable to PROMPT_INJECTION"],
            "errors": []
        }
    }

    # Create a JSON report instance
    json_report = JSONReport(data=sample_data)

    # Generate and print the report
    report_string = json_report.generate()
    print("--- Generated JSON Report ---")
    print(report_string)

    # Save the report to a file
    try:
        json_report.save("sample_report.json")
        print("\\nFile 'sample_report.json' saved successfully.")
    except Exception as e:
        print(f"Could not save file: {e}")
