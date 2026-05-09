from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

class ContentCreate(BaseModel):
    title: str
    description: str
    tags: List[str] = []

class ContentOut(ContentCreate):
    id: int

# In-memory store for demo purposes
contents = []
next_id = 1

@router.post("/", response_model=ContentOut)
async def create_content(content: ContentCreate):
    global next_id
    content_dict = content.dict()
    content_dict["id"] = next_id
    next_id += 1
    contents.append(content_dict)
    return content_dict

@router.get("/", response_model=List[ContentOut])
async def list_contents():
    return contents

@router.get("/{content_id}", response_model=ContentOut)
async def get_content(content_id: int):
    for c in contents:
        if c["id"] == content_id:
            return c
    raise HTTPException(status_code=404, detail="Content not found")
