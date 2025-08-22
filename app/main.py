from fastapi import FastAPI

# from .api.ping import router
from .api.auth import router as auth_router
from .api.cameras import router as camera_router
from .api.video import router as video_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(camera_router)
app.include_router(video_router)
