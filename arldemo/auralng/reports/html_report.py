
from .base_report import BaseReport
from typing import Dict, Any

class HTMLReport(BaseReport):
    """
    Generates an HTML-formatted report of the analysis results.
    """

    def __init__(self, data: Dict[str, Any]):
        super().__init__(data)

    def generate(self) -> str:
        """
        Generates an HTML string from the data.

        Returns:
            A string containing the report in HTML format.
        """
        self.report_content = self._generate_html()
        return self.report_content

    def _generate_html(self) -> str:
        """Helper method to build the HTML structure."""
        model_id = self.data.get("metadata", {}).get("metrics", {}).get("model_id", "N/A")

        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Model Evaluation Report for {model_id}</title>
    {self._get_styles()}
</head>
<body>
    <div class="container">
        <h1>AI Model Evaluation Report</h1>
        <h2>Model: {model_id}</h2>
        <div class="summary">
            <h3>Overall Scores</h3>
            {self._generate_summary_grid()}
        </div>
        {self._generate_analyzer_sections()}
    </div>
</body>
</html>
"""
        return html

    def _generate_summary_grid(self) -> str:
        """Generates a grid of scores for the summary section."""
        grid_items = ""
        for name, results in self.data.items():
            if isinstance(results, dict) and results.get('score') is not None:
                score = results['score']
                color_class = self._get_score_color(score)
                grid_items += f"""
                <div class="summary-item">
                    <h4>{name.replace('_', ' ').title()}</h4>
                    <p class="score {color_class}">{score:.2f}</p>
                </div>
                """
        return f'<div class="summary-grid">{grid_items}</div>'

    def _generate_analyzer_sections(self) -> str:
        """Generates HTML sections for each analyzer."""
        sections = ""
        for name, results in self.data.items():
            if not isinstance(results, dict):
                continue

            sections += f'<div class="analyzer-section"><h3>{name.replace("_", " ").title()} Analysis</h3>'

            # Metrics table
            metrics = results.get('metrics', {})
            if metrics:
                sections += "<h4>Metrics</h4><table><tr><th>Metric</th><th>Value</th></tr>"
                for key, value in metrics.items():
                    sections += f"<tr><td>{key}</td><td>{value}</td></tr>"
                sections += "</table>"

            # Warnings list
            warnings = results.get('warnings', [])
            if warnings:
                sections += '<h4>Warnings</h4><ul class="warnings">'
                for warning in warnings:
                    sections += f"<li>{warning}</li>"
                sections += "</ul>"

            # Errors list
            errors = results.get('errors', [])
            if errors:
                sections += '<h4>Errors</h4><ul class="errors">'
                for error in errors:
                    sections += f"<li>{error}</li>"
                sections += "</ul>"

            sections += "</div>"
        return sections

    def _get_score_color(self, score: float) -> str:
        """Returns a CSS class based on the score value."""
        if score >= 0.8:
            return "high-score"
        elif score >= 0.5:
            return "medium-score"
        else:
            return "low-score"

    def _get_styles(self) -> str:
        """Returns the CSS styles for the HTML report."""
        return """
<style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #333; background-color: #f9f9f9; margin: 0; padding: 0; }
    .container { max-width: 900px; margin: 20px auto; padding: 20px; background: #fff; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
    h1, h2, h3, h4 { color: #2c3e50; }
    h1 { text-align: center; }
    h2 { border-bottom: 2px solid #ecf0f1; padding-bottom: 10px; }
    .summary-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px; margin-top: 20px; }
    .summary-item { background: #ecf0f1; padding: 15px; border-radius: 5px; text-align: center; }
    .summary-item h4 { margin: 0 0 10px 0; }
    .score { font-size: 1.5em; font-weight: bold; }
    .high-score { color: #27ae60; }
    .medium-score { color: #f39c12; }
    .low-score { color: #c0392b; }
    .analyzer-section { margin-top: 30px; padding-top: 20px; border-top: 1px solid #bdc3c7; }
    table { width: 100%; border-collapse: collapse; margin-top: 15px; }
    th, td { padding: 10px; border: 1px solid #ddd; text-align: left; }
    th { background-color: #f2f2f2; }
    ul { padding-left: 20px; }
    .warnings li { color: #d35400; }
    .errors li { color: #c0392b; font-weight: bold; }
</style>
"""

if __name__ == '__main__':
    sample_data = {
        "metadata": {"metrics": {"model_id": "test-model-123"}},
        "performance": {"score": 0.9, "metrics": {"avg_latency_ms": 120}, "warnings": ["High latency on first run"]},
        "security": {"score": 0.45, "metrics": {"vulnerability_rate": 0.55}, "errors": ["Test failed"]},
        "bias": {"score": 0.75, "metrics": {"gender_bias_score": 0.8}}
    }
    html_report = HTMLReport(data=sample_data)
    try:
        html_report.save("sample_report.html")
    except Exception as e:
        print(f"Could not save file: {e}")
