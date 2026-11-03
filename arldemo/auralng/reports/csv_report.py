
import csv
import io
from typing import Dict, Any, List

from .base_report import BaseReport

class CSVReport(BaseReport):
    """
    Generates a CSV-formatted report from the analysis data.
    This report flattens the hierarchical JSON structure.
    """

    def __init__(self, data: Dict[str, Any]):
        super().__init__(data)

    def generate(self) -> str:
        """
        Generates a CSV string from the data.

        Returns:
            A string containing the report in CSV format.
        """
        output = io.StringIO()
        writer = csv.writer(output)

        # Flatten the data and write the header
        flattened_data = self._flatten_data()
        if not flattened_data:
            self.report_content = ""
            return ""

        header = flattened_data[0].keys()
        writer.writerow(header)

        # Write the data rows
        for row in flattened_data:
            writer.writerow(row.values())

        self.report_content = output.getvalue()
        return self.report_content

    def _flatten_data(self) -> List[Dict[str, Any]]:
        """
        Flattens the nested dictionary structure into a list of flat dictionaries,
        one for each analyzer.
        """
        rows = []
        for analyzer_name, results in self.data.items():
            if not isinstance(results, dict):
                continue

            row = {'analyzer': analyzer_name}
            row['score'] = results.get('score')

            # Flatten metrics
            metrics = results.get('metrics', {})
            if isinstance(metrics, dict):
                for key, value in metrics.items():
                    row[f"metric_{key}"] = value

            # Combine warnings and errors
            row['warnings'] = "; ".join(map(str, results.get('warnings', [])))
            row['errors'] = "; ".join(map(str, results.get('errors', [])))

            rows.append(row)
        return rows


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

    # Create a CSV report instance
    csv_report = CSVReport(data=sample_data)

    # Generate and print the report
    report_string = csv_report.generate()
    print("--- Generated CSV Report ---")
    print(report_string)

    # Save the report to a file
    try:
        csv_report.save("sample_report.csv")
        print("\\nFile 'sample_report.csv' saved successfully.")
    except Exception as e:
        print(f"Could not save file: {e}")
