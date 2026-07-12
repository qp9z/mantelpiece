import sqlalchemy
import sqlalchemy.orm

from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Enum, UniqueConstraint
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime
import enum

Base = declarative_base()

class MediaCategory(enum.Enum):
    movie = "movie"
    show = "show"
    book = "book"
    album = "album"
    game = "game"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    display_name = Column(String, nullable=False)
    shelf_url = Column(String, unique=True)       # their custom /shelf/koulei link
    avatar_url = Column(String)
    bio = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    shelf_items = relationship("ShelfItem", back_populates="user")

class MediaItem(Base):
    __tablename__ = "media_items"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    category = Column(Enum(MediaCategory), nullable=False)
    creator = Column(String)        # director / author / artist
    release_year = Column(Integer)
    cover_url = Column(String)
    genre = Column(String)          # used later for "top genres" recaps
    shelf_items = relationship("ShelfItem", back_populates="media_item")

class ShelfItem(Base):
    __tablename__ = "shelf_items"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    media_item_id = Column(Integer, ForeignKey("media_items.id"), nullable=False)
    is_public = Column(Boolean, default=True)
    added_at = Column(DateTime, default=datetime.utcnow)   # powers weekly recaps
    user = relationship("User", back_populates="shelf_items")
    media_item = relationship("MediaItem", back_populates="shelf_items")
    # a user shouldn't add the same media twice
    __table_args__ = (UniqueConstraint("user_id", "media_item_id"),)

class Follow(Base):
    __tablename__ = "follows"
    id = Column(Integer, primary_key=True)
    follower_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    followed_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    __table_args__ = (UniqueConstraint("follower_id", "followed_id"),)