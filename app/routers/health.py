from datetime import datetime

from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.database import get_db

router = APIRouter()


@router.get("/health")
async def health(db: AsyncIOMotorDatabase = Depends(get_db)):
    await db.command("ping")
    return {"status": "ok", "app": "facelib-server", "timestamp": datetime.now()}
