from fastapi import APIRouter, Depends
from helpers.config import Settings, get_setting

base_router = APIRouter(
    prefix="/api/v1",
)


@base_router.get("/")
async def read_root(settings: Settings = Depends(get_setting)):
    return {
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
    }