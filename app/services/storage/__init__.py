from motor.motor_asyncio import AsyncIOMotorDatabase


async def upsert_document(
    db: AsyncIOMotorDatabase,
    collection: str,
    filter: dict,
    document: dict,
) -> None:
    await db[collection].replace_one(filter, document, upsert=True)
