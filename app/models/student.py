from datetime import datetime
from pydantic import BaseModel


class PhotoUpload(BaseModel):
    filename: str
    content_type: str
    size: int
    data: bytes
    uploaded_at: datetime


class PhotoUploadResponse(BaseModel):
    filename: str
    content_type: str
    size: int
    uploaded_at: datetime
