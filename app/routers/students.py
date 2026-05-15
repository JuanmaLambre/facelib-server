from fastapi import APIRouter, Depends, UploadFile, Form
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.database import get_db
from app.models.student import PhotoUploadResponse
from app.services.storage import students as students_storage

router = APIRouter()


@router.post("/photo", response_model=PhotoUploadResponse, status_code=201)
async def upload_photo(
    photo: UploadFile,
    token: str = Form(...),
    db: AsyncIOMotorDatabase = Depends(get_db),
):
    data = await photo.read()
    return await students_storage.save_photo(
        db=db,
        filename=photo.filename or "unknown",
        content_type=photo.content_type or "application/octet-stream",
        data=data,
    )
