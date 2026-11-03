
from .base_report import BaseReport
from typing import Dict, Any, List
from io import BytesIO

try:
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib import colors
    from reportlab.lib.units import inch
except ImportError:
    print("ReportLab not found. Please install it: pip install reportlab")
    # Define dummy classes if ReportLab is not installed, so the file can be imported.
    class SimpleDocTemplate:
        def __init__(self, *args, **kwargs): pass
        def build(self, *args, **kwargs): raise ImportError("ReportLab not found.")
    Paragraph = Spacer = Table = TableStyle = object
    colors = inch = None

class PDFReport(BaseReport):
    """
    Generates a PDF-formatted report of the analysis results using ReportLab.
    """

    def __init__(self, data: Dict[str, Any]):
        super().__init__(data)
        if 'SimpleDocTemplate' in globals() and SimpleDocTemplate.__name__ == 'SimpleDocTemplate':
            self.is_reportlab_installed = True
        else:
            self.is_reportlab_installed = False

    def generate(self) -> bytes:
        """
        Generates the PDF content as a byte string.

        Returns:
            A byte string containing the PDF report.
        """
        if not self.is_reportlab_installed:
            raise ImportError("Cannot generate PDF report because ReportLab is not installed.")

        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=(8.5 * inch, 11 * inch))
        styles = getSampleStyleSheet()
        story = []

        model_id = self.data.get("metadata", {}).get("metrics", {}).get("model_id", "N/A")

        # Title
        story.append(Paragraph(f"AI Model Evaluation Report", styles['h1']))
        story.append(Paragraph(f"Model: {model_id}", styles['h2']))
        story.append(Spacer(1, 0.25 * inch))

        # Analyzer sections
        for name, results in self.data.items():
            if not isinstance(results, dict):
                continue

            story.append(Paragraph(f"{name.replace('_', ' ').title()} Analysis", styles['h3']))

            if results.get('score') is not None:
                story.append(Paragraph(f"Score: {results['score']:.2f}", styles['Normal']))

            # Metrics
            metrics = results.get('metrics', {})
            if metrics:
                story.append(self._create_table(metrics, "Metric", "Value"))

            # Warnings
            warnings = results.get('warnings', [])
            if warnings:
                story.append(Paragraph("Warnings:", styles['h4']))
                for w in warnings:
                    story.append(Paragraph(f"- {w}", styles['Normal']))

            # Errors
            errors = results.get('errors', [])
            if errors:
                story.append(Paragraph("Errors:", styles['h4']))
                for e in errors:
                    story.append(Paragraph(f"- {e}", styles['Normal']))

            story.append(Spacer(1, 0.2 * inch))

        doc.build(story)
        self.report_content = buffer.getvalue()
        return self.report_content

    def _create_table(self, data: Dict, col1_header: str, col2_header: str) -> Table:
        """Helper to create a two-column table from a dictionary."""
        table_data = [[col1_header, col2_header]] + list(data.items())
        t = Table(table_data, colWidths=[3 * inch, 3 * inch])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        return t

if __name__ == '__main__':
    sample_data = {
        "metadata": {"metrics": {"model_id": "test-model-123"}},
        "performance": {"score": 0.9, "metrics": {"avg_latency_ms": 120}, "warnings": ["High latency on first run"]},
        "security": {"score": 0.45, "metrics": {"vulnerability_rate": 0.55}, "errors": ["Test failed"]},
    }

    try:
        pdf_report = PDFReport(data=sample_data)
        pdf_report.save("sample_report.pdf")
    except ImportError as e:
        print(e)
    except Exception as e:
        print(f"Could not save file: {e}")
