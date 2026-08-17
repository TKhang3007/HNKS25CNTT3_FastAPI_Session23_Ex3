from fastapi import APIRouter
from schemas.auth_schema import LoginRequest
from services.auth_service import login_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
def login(data: LoginRequest):
    return login_user(data.username, data.password)