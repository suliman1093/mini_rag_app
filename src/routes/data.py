from fastapi import APIRouter, Depends, UploadFile, File, status
from fastapi.responses import JSONResponse
from helpers.config import Settings, get_setting
from controllers import DataController, ProjectController
import os
import aiofiles
from models.enums import ResponseSignal
import logging

logger = logging.getLogger(__name__)

data_router = APIRouter(
    prefix="/api/v1/data",
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str, file: UploadFile,
                      settings: Settings = Depends(get_setting)):

    # validate the file properties
    data_controller = DataController()
    is_valid , message = data_controller.validate_uploaded_file(file = file)
    if not is_valid:
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"message": message})
    
    file_path = data_controller.generate_unique_file_name(orig_file_name = file.filename, project_id = project_id)

    #chunking the file
    try:
        async with aiofiles.open(file_path, mode="wb") as f:
            while chunk := await file.read(settings.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:
        logger.error(f"Error uploading file: {e}")
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"message": ResponseSignal.FILE_UPLOAD_ERROR.value})
    
    return JSONResponse(status_code=status.HTTP_200_OK, content={"message": ResponseSignal.FILE_UPLOAD_SUCCESS.value})