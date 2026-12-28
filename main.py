from fastapi import HTTPException
from pydantic import BaseModel, EmailStr
import hashlib
import secrets

users = {}


class User(BaseModel):
    name: str
    email: EmailStr
    password: str


def hash_password(password):
    salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 600000
    )
    return salt + ":" + hashed.hex()


def register(user):
    email = user.email.lower()

    if email in users:
        raise HTTPException(status_code=409, detail="Email already registered")

    if len(user.password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")

    users[email] = {
        "name": user.name,
        "email": email,
        "password_hash": hash_password(user.password)
    }

    return {"message": "Registration successful"}