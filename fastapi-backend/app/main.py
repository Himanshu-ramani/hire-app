from fastapi import FastAPI
from app.api import users, auth
from app.db.database import engine, Base
from app.models import user

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(auth.router)

@app.get("/")
def home():
    return {"message": "FastAPI with PostgreSQL running"}