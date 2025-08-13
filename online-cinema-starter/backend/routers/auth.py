
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.hash import bcrypt
from models import User, Device
from schemas import UserCreate, Login, Token, UserOut, DeviceIn, DeviceOut
from deps import get_db, get_current_user
from auth_utils import create_access_token
from settings import settings

router = APIRouter(prefix="/auth", tags=["auth"])

SUB_LIMITS = {"free": 1, "standard": 4, "pro": 8}

@router.post("/register", response_model=UserOut)
def register(data: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email==data.email).first():
        raise HTTPException(400, "Email already used")
    user = User(email=data.email, password_hash=bcrypt.hash(data.password), language=data.language)
    db.add(user); db.commit(); db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(data: Login, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email==data.email).first()
    if not user or not bcrypt.verify(data.password, user.password_hash):
        raise HTTPException(401, "Bad credentials")
    token = create_access_token({"id": user.id, "role": user.role})
    return {"access_token": token}

@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user

@router.post("/devices/register", response_model=DeviceOut)
def register_device(device: DeviceIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    limit = SUB_LIMITS.get(user.subscription_tier, 1)
    current = db.query(Device).filter(Device.user_id == user.id).count()
    if current >= limit:
        raise HTTPException(403, f"Device limit reached for tier '{user.subscription_tier}'")
    dev = Device(user_id=user.id, name=device.name)
    db.add(dev); db.commit(); db.refresh(dev)
    return dev
