from fastapi import FastAPI
from app.models.repository import Base
from app.core.database import engine
from app.api.repositories import router as repo_router

app = FastAPI(title="GitHub Repository Service")

app.include_router(repo_router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database tables are ready.")
