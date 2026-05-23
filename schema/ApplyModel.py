from pydantic import BaseModel


class ApplyForm(BaseModel):
    name: str
    student_number: str
    phone_number: str
    why_ana: str
    what_do_ana: str

