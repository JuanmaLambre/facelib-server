from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import get_db
from app.models.student import PhotoUploadResponse


@pytest.fixture
def mock_db():
    return MagicMock()


@pytest.fixture
def client(mock_db):
    app.dependency_overrides[get_db] = lambda: mock_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_upload_photo_returns_201(client):
    fake_response = PhotoUploadResponse(
        filename="foto.jpg",
        content_type="image/jpeg",
        size=15,
        uploaded_at=datetime.now(),
    )
    with patch("app.routers.students.students_storage.save_photo", new=AsyncMock(return_value=fake_response)):
        response = client.post(
            "/students/photo",
            data={"token": "fake-token"},
            files={"photo": ("foto.jpg", b"fake-image-data", "image/jpeg")},
        )
    assert response.status_code == 201
    body = response.json()
    assert body["filename"] == "foto.jpg"
    assert body["content_type"] == "image/jpeg"
    assert body["size"] == 15
