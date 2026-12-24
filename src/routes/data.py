from fastapi import APIRouter, Depends, UploadFile, File
from helpers.config import Settings, get_setting

data_router = APIRouter(
    prefix="/api/v1/data",
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile,
                      settings: Settings = Depends(get_setting)):

    # validate the file
    