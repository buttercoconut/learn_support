from pydantic import BaseModel
from typing import List

class Student(BaseModel):
    id: int
    name: str
    grade: int
    answers: List[int]  # simple numeric answers
    level: str = None
