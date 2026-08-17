import bcrypt
from datetime import datetime, timezone, timedelta
import jwt
from fastapi import HTTPException, status
import os
from dotenv import load_dotenv


load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY chưa được cấu hình trong file .env")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def hash_password(password: str, cost_factor: int = 12) -> str:
    # chuyển đổi pass từ string sang byte
    password_bytes = password.encode("utf-8")
    # Sinh ra 1 đoạn salt ngẫu nhiên
    salt = bcrypt.gensalt(rounds=cost_factor)
    # Tiến hành băm mật khẩu
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    # trả lại string để lưu lên database
    return hashed_password.decode("utf-8")

def verify_password(plain_password: str, hash_password: str) -> bool:
    password_bytes = plain_password.encode("utf-8")
    hashed_bytes = hash_password.encode("utf-8")

    return bcrypt.checkpw(password_bytes, hashed_bytes)



def create_access_token(username: str) -> str:

    now = datetime.now(timezone.utc)

    expire = now + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": username,
        "iat": now,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def verify_access_token(token: str) -> str:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token"
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if not username:
            raise credentials_exception

        return username

    except jwt.ExpiredSignatureError:
        raise credentials_exception

    except jwt.InvalidTokenError:
        raise credentials_exception
