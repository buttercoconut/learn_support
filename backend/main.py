from fastapi import FastAPI
from .api import assessment, content

app = FastAPI(title="Learning Support API")

# Include routers
app.include_router(assessment.router, prefix="/assessment", tags=["assessment"])
app.include_router(content.router, prefix="/content", tags=["content"])

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the Learning Support API"}
