from fastapi import FastAPI
from app import models
from app.database import engine
from app.routes import auth, users

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI JWT Auth System")

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI JWT Authentication System"}
