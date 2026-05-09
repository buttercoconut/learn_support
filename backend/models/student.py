from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    id: int
    name: str
    grade: int
    learning_level: Optional[str] = None
    # Additional fields can be added as needed
