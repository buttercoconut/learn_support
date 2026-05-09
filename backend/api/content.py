from fastapi import APIRouter
from pydantic import BaseModel

class Content(BaseModel):
    id: int
    title: str
    description: str
    image: str

router = APIRouter()

@router.get("/{content_id}", response_model=Content)
async def get_content(content_id: int):
    # placeholder content
    return Content(
        id=content_id,
        title=f"Content {content_id}",
        description="Sample description.",
        image="https://via.placeholder.com/150"
    )
