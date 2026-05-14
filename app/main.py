from contextlib import asynccontextmanager

from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient

from app.config import settings
from app import database
from app.routers.health import router as health_router
from app.routers.students import router as students_router

is_dev = settings.env == "development"


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.client = AsyncIOMotorClient(settings.mongodb_url)
    yield
    database.client.close()


app = FastAPI(
    title="facelib-server",
    lifespan=lifespan,
    docs_url="/docs" if is_dev else None,
    redoc_url=None,
    openapi_url="/openapi.json" if is_dev else None,
)

app.include_router(health_router, tags=["health"])
app.include_router(students_router, prefix="/students", tags=["students"])
