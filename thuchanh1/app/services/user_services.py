from sqlalchemy.orm import Session
from app.schemas.user_schemas import UserCreate
from app.models.user_model import UserModel
from fastapi import HTTPException, status
from app.cores.security import hash_password, verify_password, create_access_token

def create_user (db : Session, user: UserCreate):
    exist_user = db.query(UserModel).filter(UserModel.user_name == user.username).first()

    if exist_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username da ton tai"
        )

    hashed_password = hash_password(user.password)
    new_user = UserModel(
        user_name = user.username,
        hashed_password = hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def login_user(
    db: Session,
    username: str,
    password: str
):
    # Tìm user theo username
    user = (
        db.query(UserModel)
        .filter(
            UserModel.user_name == username
        )
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    password_correct = verify_password(
        password,
        user.hashed_password
    )

    if not password_correct:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        username=user.user_name
    )

    return access_token