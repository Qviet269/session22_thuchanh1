from pydantic import BaseModel, ConfigDict, Field


class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str


class UserLogin(UserBase):
    password: str


class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(
        from_attributes=True
    )

    username: str = Field(
        validation_alias="user_name"
    )


class TokenResponse(BaseModel):
    access_token: str
    token_type: str