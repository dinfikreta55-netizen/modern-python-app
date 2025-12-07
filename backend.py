from fastapi import FastAPI
from db import User, SessionLocal

api = FastAPI()

@api.post("/register")
async def register(username: str, password: str):
    db = SessionLocal()
    if db.query(User).filter(User.username == username).first():
        return {"ok": False, "msg": "User exists"}

    u = User(username=username, password=password)
    db.add(u)
    db.commit()
    return {"ok": True}

@api.post("/login")
async def login(username: str, password: str):
    db = SessionLocal()
    user = db.query(User).filter(User.username == username, User.password == password).first()
    if user:
        return {"ok": True}
    return {"ok": False, "msg": "Invalid"}
