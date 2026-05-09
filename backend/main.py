from fastapi import FastAPI
from .api import user, content

app = FastAPI(title="Learn Support API")

app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(content.router, prefix="/content", tags=["content"])

@app.get("/")
async def read_root():
    return {"message": "Welcome to Learn Support API"}
