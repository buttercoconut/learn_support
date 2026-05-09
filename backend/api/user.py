from fastapi import APIRouter
from ..models.student import Student

router = APIRouter()

@router.get("/", response_model=list[Student])
async def list_students():
    # Dummy data
    return [Student(id=1, name="Alice", grade=1, level="Beginner")]
