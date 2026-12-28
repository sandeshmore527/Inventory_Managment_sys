from fastapi import FastAPI
from main import User, register

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Shop Inventory API"}


@app.post("/register", status_code=201)
def user_register(user: User):
    return register(user)