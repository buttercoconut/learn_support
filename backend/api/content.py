from fastapi import APIRouter
from ..models.content import Content

router = APIRouter()

@router.get("/", response_model=list[Content])
async def list_contents():
    # Dummy data
    return [Content(id=1, title="Math Basics", description="Intro to arithmetic", level="Grade 1")]
