from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, Depends
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db_client = AsyncIOMotorClient(settings.mongodb_url)
    yield
    app.state.db_client.close()


is_dev = settings.env == "development"

app = FastAPI(
    title="facelib-server",
    lifespan=lifespan,
    docs_url="/docs" if is_dev else None,
    redoc_url=None,
    openapi_url="/openapi.json" if is_dev else None,
)


def get_db() -> AsyncIOMotorDatabase:
    return app.state.db_client[settings.database_name]


@app.get("/health")
async def health(db: AsyncIOMotorDatabase = Depends(get_db)):
    await db.command("ping")
    return {"status": "ok", "app": "facelib-server", "timestamp": datetime.now()}
