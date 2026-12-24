from .BaseController import BaseController
from fastapi import APIRouter, Depends, UploadFile, File

class DataController(BaseController):
    def __init__(self):
        super().__init__()
    
    def validate_uploaded_file(self, file:UploadFile):
        # validate the uploaded file
        
