from sqlmodel import create_engine
from sqlalchemy.ext.asyncio import AsyncEngine 
from src.config import Config

engine = AsyncEngine(create_engine( # creating async engine for async db
    url=Config.DATABASE_URL,
    echo=True
))