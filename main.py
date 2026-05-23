from fastapi import FastAPI, UploadFile, File, Form
import uvicorn

from error.StudentNumberError import StudentNumberError
from utils.DatabaseManager import DatabaseManager
from schema.ApplyModel import ApplyForm

app = FastAPI()
db = DatabaseManager()


@app.post("/ana-apply")
async def ana_apply(
    name: str = Form(...),
    student_number: str = Form(...),
    phone_number: str = Form(...),
    why_ana: str = Form(...),
    what_do_ana: str = Form(...),
    portfolio: UploadFile = File(...)
):
    if len(student_number) != 6:
        raise StudentNumberError("학번이 잘못 입력되었습니다.")

    form = ApplyForm(
        name=name,
        student_number=student_number,
        phone_number=phone_number,
        why_ana=why_ana,
        what_do_ana=what_do_ana
    )

    await db.save_application(form, portfolio)

    return {"message": "지원서가 성공적으로 제출되었습니다."}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)