from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.config import settings

client: AsyncIOMotorClient | None = None


def get_db() -> AsyncIOMotorDatabase:
    return client[settings.database_name]
