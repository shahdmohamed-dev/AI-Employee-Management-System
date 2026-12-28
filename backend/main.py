from fastapi import Depends, FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from core.config import settings
from core.oauth import get_current_user
from apis.base import api_router
from models import User
from schemas.user import UserResponse


def include_router(app):
    app.include_router(api_router)


def start_application():
    app = FastAPI(title=settings.PROJECT_TITLE, version=settings.PROJECT_VERSION)
    include_router(app)
    return app


app = start_application()


@app.get("/")
def hello():
    return {"msg": "Hello Employee System"}


@app.get("/app", include_in_schema=False)
def frontend():
    return FileResponse(Path(__file__).resolve().parent / "frontend" / "index.html")


@app.get("/auth/me", response_model=UserResponse)
def current_account(user: User = Depends(get_current_user)):
    return user
