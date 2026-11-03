
from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseReport(ABC):
    """
    Abstract base class for all report generators.
    """

    def __init__(self, data: Dict[str, Any]):
        """
        Initializes the BaseReport.

        Args:
            data: The analysis data to be formatted into a report.
        """
        if not isinstance(data, dict):
            raise TypeError("Report data must be a dictionary.")
        self.data = data
        self.report_content = None

    @abstractmethod
    def generate(self) -> Any:
        """
        Generates the report content.
        The return type can be a string, bytes, or any other format
        that is appropriate for the report type.
        """
        pass

    def save(self, file_path: str):
        """
        Saves the generated report to a file.
        This method handles both text and binary content.
        """
        if self.report_content is None:
            self.generate()

        mode = 'wb' if isinstance(self.report_content, bytes) else 'w'
        encoding = None if 'b' in mode else 'utf-8'

        try:
            with open(file_path, mode, encoding=encoding) as f:
                f.write(self.report_content)
            print(f"Report successfully saved to {file_path}")
        except IOError as e:
            print(f"Error saving report to {file_path}: {e}")


if __name__ == '__main__':
    # --- Example Usage ---

    # A concrete implementation for demonstration
    class SimpleTextReport(BaseReport):
        def generate(self) -> str:
            report_lines = ["--- Analysis Report ---"]
            for analyzer, results in self.data.items():
                report_lines.append(f"\\n## {analyzer.capitalize()} Analysis")
                score = results.get('score')
                if score is not None:
                    report_lines.append(f"Score: {score:.2f}")

                metrics = results.get('metrics', {})
                if metrics:
                    report_lines.append("Metrics:")
                    for key, value in metrics.items():
                        report_lines.append(f"  - {key}: {value}")

            self.report_content = "\\n".join(report_lines)
            return self.report_content

    # Sample data
    sample_data = {
        "metadata": {"score": None, "metrics": {"model_id": "test-model"}},
        "performance": {"score": 0.85, "metrics": {"avg_latency_ms": 120}},
        "security": {"score": 0.95, "metrics": {"vulnerability_rate": 0.05}}
    }

    # Create a report instance
    text_report = SimpleTextReport(data=sample_data)

    # Generate and print the report
    report_string = text_report.generate()
    print("--- Generated Report Content ---")
    print(report_string)

    # Save the report to a file
    try:
        text_report.save("sample_report.txt")
    except Exception as e:
        print(f"Could not save file: {e}")
