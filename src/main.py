from fastapi import FastAPI
import uvicorn
from routes import base ,data
from helpers.config import get_setting

app = FastAPI(title=get_setting().APP_NAME, version=get_setting().APP_VERSION)
app.include_router(base.base_router)
app.include_router(data.data_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)