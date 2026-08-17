from app.db.database import Base
from sqlalchemy import Column, String, Integer

class UserModel (Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_name = Column(String(100), nullable=False, unique=True)
    hashed_password = Column(String(100), nullable=False)
    