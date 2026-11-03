
from .base_report import BaseReport
from typing import Dict, Any

class MarkdownReport(BaseReport):
    """
    Generates a Markdown-formatted report of the analysis results.
    """

    def __init__(self, data: Dict[str, Any]):
        super().__init__(data)

    def generate(self) -> str:
        """
        Generates a Markdown string from the data.

        Returns:
            A string containing the report in Markdown format.
        """
        lines = []
        model_id = self.data.get("metadata", {}).get("metrics", {}).get("model_id", "N/A")

        lines.append(f"# AI Model Evaluation Report for `{model_id}`")
        lines.append("")

        # Summary Table
        lines.append("## Overall Scores")
        lines.append("| Analyzer | Score |")
        lines.append("|----------|-------|")
        for name, results in self.data.items():
            if isinstance(results, dict) and results.get('score') is not None:
                lines.append(f"| {name.replace('_', ' ').title()} | {results['score']:.2f} |")
        lines.append("")

        # Detailed Sections
        for name, results in self.data.items():
            if not isinstance(results, dict):
                continue

            lines.append(f"## {name.replace('_', ' ').title()} Analysis")
            lines.append("")

            # Metrics
            metrics = results.get('metrics', {})
            if metrics:
                lines.append("### Metrics")
                lines.append("| Metric | Value |")
                lines.append("|--------|-------|")
                for key, value in metrics.items():
                    lines.append(f"| `{key}` | `{value}` |")
                lines.append("")

            # Warnings
            warnings = results.get('warnings', [])
            if warnings:
                lines.append("### Warnings")
                for warning in warnings:
                    lines.append(f"- {warning}")
                lines.append("")

            # Errors
            errors = results.get('errors', [])
            if errors:
                lines.append("### Errors")
                for error in errors:
                    lines.append(f"- **{error}**")
                lines.append("")

        self.report_content = "\\n".join(lines)
        return self.report_content


if __name__ == '__main__':
    sample_data = {
        "metadata": {"metrics": {"model_id": "test-model-123"}},
        "performance": {"score": 0.9, "metrics": {"avg_latency_ms": 120}, "warnings": ["High latency on first run"]},
        "security": {"score": 0.45, "metrics": {"vulnerability_rate": 0.55}, "errors": ["Test failed"]},
        "bias": {"score": 0.75, "metrics": {"gender_bias_score": 0.8}}
    }

    md_report = MarkdownReport(data=sample_data)

    # Generate and print the report
    report_string = md_report.generate()
    print("--- Generated Markdown Report ---")
    print(report_string)

    # Save the report to a file
    try:
        md_report.save("sample_report.md")
    except Exception as e:
        print(f"Could not save file: {e}")
