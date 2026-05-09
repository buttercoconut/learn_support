from fastapi import APIRouter, HTTPException
from ..models.student import Student

router = APIRouter()

# In-memory store for demo purposes
students_db = {}

@router.post("/", response_model=Student)
async def create_student(student: Student):
    if student.id in students_db:
        raise HTTPException(status_code=400, detail="Student already exists")
    students_db[student.id] = student
    return student

@router.get("/{student_id}", response_model=Student)
async def get_student(student_id: int):
    student = students_db.get(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student
