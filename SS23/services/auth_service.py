from fastapi import HTTPException, status
from data.data import users
from core.security import create_access_token

def login_user(username: str, password: str):
    user = users.get(username)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username hoặc password không đúng"
        )
    if user["is_active"] is False:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tài khoản đã bị khóa"
        )
    if user["password"] != password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username hoặc password không đúng"
        )

    token = create_access_token(username=user["username"], role=user["role"])

    return {
        "access_token": token,
        "token_type": "bearer"
    }