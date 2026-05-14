from contextlib import asynccontextmanager
import os
from datetime import datetime

from fastapi import FastAPI, Depends
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "facelib")


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db_client = AsyncIOMotorClient(MONGODB_URL)
    yield
    app.state.db_client.close()


app = FastAPI(title="facelib-server", lifespan=lifespan)


def get_db() -> AsyncIOMotorDatabase:
    return app.state.db_client[DATABASE_NAME]


@app.get("/health")
async def health(db: AsyncIOMotorDatabase = Depends(get_db)):
    await db.command("ping")
    return {"status": "ok", "app": "facelib-server", "timestamp": datetime.now()}
