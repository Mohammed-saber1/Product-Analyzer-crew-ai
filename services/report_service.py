import os
from core.config import settings

class ReportService:
    def __init__(self):
        self.output_dir = settings.OUTPUT_DIR
        os.makedirs(self.output_dir, exist_ok=True)

    def get_report_path(self, session_id: str):
        return os.path.join(self.output_dir, f"report_{session_id}.html")

    def save_report(self, session_id: str, html_content: str):
        path = self.get_report_path(session_id)
        with open(path, "w") as f:
            f.write(html_content)
        return path

report_service = ReportService()
