from pathlib import Path

from fastapi import UploadFile

from schema.ApplyModel import ApplyForm


class DatabaseManager:
    def __init__(self):
        self.database_dir = Path("database")
        self.database_dir.mkdir(exist_ok=True)

    async def save_application(self, form: ApplyForm, portfolio: UploadFile):
        file_path = self.database_dir / f"{form.student_number}.json"

        file_path.write_text(form.model_dump_json(indent=2), encoding="utf-8")

        portfolio_path = self.database_dir / f"{form.student_number}_porfolio.{Path(portfolio.filename or 'portfolio').name.split(".")[-1]}"
        portfolio_path.write_bytes(await portfolio.read())
