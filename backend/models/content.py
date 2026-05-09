from pydantic import BaseModel

class Content(BaseModel):
    id: int
    title: str
    description: str
    image: str
