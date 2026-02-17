import json
from datetime import datetime
from pathlib import Path
from jinja2 import Template
import weasyprint


class ReportGenerator:

    def __init__(self, results):

        self.results = results
        self.output_dir = Path("reports")
        self.output_dir.mkdir(exist_ok=True)

    def generate_json(self, path):

        with open(path, "w") as f:
            json.dump(self.results, f, indent=4)

    def generate_html(self, path):

        template = Template("""
        <html>
        <body>
        <h1>CloudCracker Report</h1>
        <pre>{{ results }}</pre>
        </body>
        </html>
        """)

        html = template.render(results=json.dumps(self.results, indent=4))

        with open(path, "w") as f:
            f.write(html)

        return html

    def generate_pdf(self, html, path):

        weasyprint.HTML(string=html).write_pdf(path)

    def generate(self, format="json"):

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        if format == "json":

            path = self.output_dir / f"report_{timestamp}.json"
            self.generate_json(path)
            return path

        if format == "html":

            path = self.output_dir / f"report_{timestamp}.html"
            html = self.generate_html(path)
            return path

        if format == "pdf":

            html_path = self.output_dir / f"report_{timestamp}.html"
            pdf_path = self.output_dir / f"report_{timestamp}.pdf"

            html = self.generate_html(html_path)
            self.generate_pdf(html, pdf_path)

            return pdf_path
