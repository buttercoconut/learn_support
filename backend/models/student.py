"""Pydantic models for the Student entity.

The Student model contains the fields required for the diagnostic
algorithm.  The `StudentCreate` model is used for POST requests while
`StudentRead` is used for responses.
"""

from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    name: str = Field(..., example="Alice Smith")
    age: int = Field(..., ge=0, le=120, example=10)
    gender: str = Field(..., example="female")
    grade: int = Field(..., ge=1, le=12, example=5)
    learning_style: Optional[str] = Field(
        None, example="visual"
    )  # e.g. visual, auditory, kinesthetic


class StudentCreate(StudentBase):
    pass


class StudentRead(StudentBase):
    id: int
    created_at: date

    class Config:
        orm_mode = True
