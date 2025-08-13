
from pydantic import BaseModel, EmailStr
from typing import Optional, List, Any

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    language: str = "ru"

class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: str
    language: str
    subscription_tier: str
    class Config:
        from_attributes = True

class Login(BaseModel):
    email: EmailStr
    password: str

class DeviceIn(BaseModel):
    name: str

class DeviceOut(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class ContentIn(BaseModel):
    type: str
    title: str
    description: str
    year: int
    country: str
    genres: List[str]
    poster_url: str
    backdrop_url: str
    trailer_url: Optional[str] = None
    sources: list[dict] = []
    subtitle_tracks: list[dict] = []

class ContentOut(BaseModel):
    id: int
    type: str
    title: str
    description: str
    year: int
    country: str
    genres: str
    poster_url: str
    backdrop_url: str
    trailer_url: Optional[str] = None
    sources: list[dict]
    subtitle_tracks: list[dict]
    rating: float
    class Config:
        from_attributes = True

class EpisodeIn(BaseModel):
    season: int
    episode: int
    title: str
    description: str = ""
    sources: list[dict] = []
    subtitle_tracks: list[dict] = []

class RatingIn(BaseModel):
    score: float

