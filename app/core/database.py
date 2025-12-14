from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from typing import AsyncGenerator
from contextlib import asynccontextmanager
from app.core.config import settings

engine = create_async_engine(
    settings.database_url, 
    echo=False, #чтобы выключить логи нужно написать False 
    connect_args={"timeout": 30, "check_same_thread": False}
)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Для API endpoints"""
    async with async_session() as session:
        yield session

@asynccontextmanager
async def get_db_session():
    """Для background задач и симуляции"""
    session = async_session()
    try:
        yield session
        await session.commit()
    except Exception:
        await session.rollback()
        raise
    finally:
        await session.close()

class Base(DeclarativeBase):
    pass
