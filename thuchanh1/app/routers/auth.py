from fastapi import APIRouter, status, HTTPException, Depends, Header
from app.schemas.user_schemas import UserCreate, UserResponse, UserLogin, TokenResponse
from sqlalchemy.orm import Session
from app.db.database import get_db
import app.services.user_services as user_services
from app.cores.security import verify_access_token

router_auth = APIRouter(
    prefix=("/api"),
    tags=["Authentication"]
)

@router_auth.post("/register", status_code=status.HTTP_201_CREATED, response_model= UserResponse)
def register_user (user: UserCreate, db: Session = Depends(get_db)):
    data = user_services.create_user(db, user)
    return data

@router_auth.post("/login",response_model=TokenResponse)
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    access_token = user_services.login_user(db, user.username, user.password)
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router_auth.get("/profile")
def get_profile(
    authorization: str = Header(...)
):
    # Kiểm tra Authorization có đúng dạng Bearer không
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authorization header"
        )

    # Lấy JWT ra khỏi Header
    token = authorization.replace(
        "Bearer ",
        "",
        1
    )

    # Kiểm tra JWT
    username = verify_access_token(token)

    return {
        "message": f"Welcome, {username}!"
    }