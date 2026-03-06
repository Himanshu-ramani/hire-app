from fastapi import APIRouter, Depends
from app.core.security import get_current_user

router = APIRouter(prefix="/users")


@router.get("/me")
def get_profile(user = Depends(get_current_user)):
    return user