from fastapi import FastAPI
from .api import user, content, assessment

app = FastAPI(title="Learn Support API")

app.include_router(user.router, prefix="/api/user", tags=["user"])
app.include_router(content.router, prefix="/api/content", tags=["content"])
app.include_router(assessment.router, prefix="/api/assessment", tags=["assessment"])
