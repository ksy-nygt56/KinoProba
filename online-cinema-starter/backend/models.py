
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text, JSON, Enum, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String, default="user")  # user | admin
    language: Mapped[str] = mapped_column(String, default="ru")
    subscription_tier: Mapped[str] = mapped_column(String, default="free")  # free | standard | pro
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    devices = relationship("Device", back_populates="user", cascade="all, delete-orphan")
    ratings = relationship("Rating", back_populates="user", cascade="all, delete-orphan")
    likes = relationship("Like", back_populates="user", cascade="all, delete-orphan")

class Device(Base):
    __tablename__ = "devices"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    user = relationship("User", back_populates="devices")

class Content(Base):
    __tablename__ = "content"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    type: Mapped[str] = mapped_column(String, index=True)  # movie | series
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(Text)
    year: Mapped[int] = mapped_column(Integer, index=True)
    country: Mapped[str] = mapped_column(String, index=True)
    genres: Mapped[str] = mapped_column(String, index=True)  # comma separated
    poster_url: Mapped[str] = mapped_column(String)
    backdrop_url: Mapped[str] = mapped_column(String)
    trailer_url: Mapped[str] = mapped_column(String, nullable=True)
    sources: Mapped[dict] = mapped_column(JSON, default=dict)  # [{quality, lang, url}]
    subtitle_tracks: Mapped[dict] = mapped_column(JSON, default=dict)  # [{lang, label, url}]
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    episodes = relationship("Episode", back_populates="content", cascade="all, delete-orphan")
    ratings = relationship("Rating", back_populates="content", cascade="all, delete-orphan")
    likes = relationship("Like", back_populates="content", cascade="all, delete-orphan")

class Episode(Base):
    __tablename__ = "episodes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    content_id: Mapped[int] = mapped_column(ForeignKey("content.id", ondelete="CASCADE"))
    season: Mapped[int] = mapped_column(Integer, index=True)
    episode: Mapped[int] = mapped_column(Integer, index=True)
    title: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text, default="")
    sources: Mapped[dict] = mapped_column(JSON, default=dict)
    subtitle_tracks: Mapped[dict] = mapped_column(JSON, default=dict)
    content = relationship("Content", back_populates="episodes")
    __table_args__ = (UniqueConstraint("content_id","season","episode", name="uq_episode"),)

class Rating(Base):
    __tablename__ = "ratings"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    content_id: Mapped[int] = mapped_column(ForeignKey("content.id", ondelete="CASCADE"))
    score: Mapped[float] = mapped_column(Float)
    user = relationship("User", back_populates="ratings")
    content = relationship("Content", back_populates="ratings")
    __table_args__ = (UniqueConstraint("user_id","content_id", name="uq_user_content_rating"),)

class Like(Base):
    __tablename__ = "likes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    content_id: Mapped[int] = mapped_column(ForeignKey("content.id", ondelete="CASCADE"))
    user = relationship("User", back_populates="likes")
    content = relationship("Content", back_populates="likes")
    __table_args__ = (UniqueConstraint("user_id","content_id", name="uq_user_content_like"),)
