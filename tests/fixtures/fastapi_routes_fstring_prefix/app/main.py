from app.api.routes import users
from app.core.config import settings
from fastapi import FastAPI

app = FastAPI()

app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
