from fastapi import APIRouter, Depends
from ..models.student import Student
from ..services.assessment_service import assess_student

router = APIRouter()

@router.post("/diagnose")
async def diagnose(student: Student):
    level = assess_student(student.answers)
    return {"student_id": student.id, "predicted_level": level}
