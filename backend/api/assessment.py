from fastapi import APIRouter, HTTPException
from ..models.student import Student
from ..services.assessment_service import assess_student

router = APIRouter()

@router.post("/diagnose", response_model=dict)
async def diagnose(student: Student):
    result = assess_student(student)
    return result
