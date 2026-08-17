from fastapi import FastAPI
from app.db.database import engine, Base, get_db
from app.models.user_model import UserModel
from app.routers.auth import router_auth


app = FastAPI(docs_url="/", title="Manager DevConnect")

Base.metadata.create_all(bind=engine)

app.include_router(router_auth)

@app.get("/test")
def get_root():
    return{"message": "Server đang được khởi chạy"}