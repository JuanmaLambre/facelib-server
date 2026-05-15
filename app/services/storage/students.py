from datetime import datetime

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.models.student import PhotoUpload, PhotoUploadResponse
from app.services.storage import upsert_document
from app.services.storage.collections import Collection


async def save_photo(db: AsyncIOMotorDatabase, filename: str, content_type: str, data: bytes) -> PhotoUploadResponse:
    upload = PhotoUpload(
        filename=filename,
        content_type=content_type,
        size=len(data),
        data=data,
        uploaded_at=datetime.now(),
    )
    await upsert_document(db, Collection.PHOTOS, {"filename": upload.filename}, upload.model_dump())
    return PhotoUploadResponse(
        filename=upload.filename,
        content_type=upload.content_type,
        size=upload.size,
        uploaded_at=upload.uploaded_at,
    )
