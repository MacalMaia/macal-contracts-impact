from fastapi import APIRouter

router = APIRouter()


@router.post("/ensure")
async def ensure_user() -> dict:
    return {}


@router.get("/me")
async def me() -> dict:
    return {}
