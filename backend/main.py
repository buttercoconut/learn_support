"""FastAPI application entry point.

This module wires together the routers, database, and background tasks.
It also exposes a simple health‑check endpoint that can be used by
CI/CD pipelines or container orchestrators.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from .routes.user import router as user_router
from .routes.diagnostic import router as diagnostic_router

# Import database (SQLAlchemy) and create tables on startup
from .database import engine, Base

app = FastAPI(
    title="LearnSupport Backend",
    description="Backend for the LearnSupport educational platform.",
    version="0.1.0",
)

# Allow CORS for local dev – in production you should restrict origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user_router, prefix="/users", tags=["users"])
app.include_router(diagnostic_router, prefix="/diagnostics", tags=["diagnostics"])

# Health‑check endpoint
@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}

# Create tables on startup
@app.on_event("startup")
async def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
