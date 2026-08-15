import sys

# from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from config import settings

# # SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"
# SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"

# # engine = create_engine(
# #     SQLALCHEMY_DATABASE_URL,
# #     connect_args={"check_same_thread": False},
# # )
# engine = create_async_engine(
#     SQLALCHEMY_DATABASE_URL,
#     connect_args={"check_same_thread": False},
# )


database_url = settings.database_url

# psycopg async mode is incompatible with Windows ProactorEventLoop.
# Use asyncpg automatically for local Windows runtime when needed.
if sys.platform == "win32" and database_url.startswith("postgresql+psycopg://"):
    database_url = database_url.replace(
        "postgresql+psycopg://", "postgresql+asyncpg://", 1
    )

engine = create_async_engine(database_url)

# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
AsyncSessionLocal = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

# Expire on Commit = False
# Prevents issues with expired objects after a commit
# SQLAlchemy loads objects lazily when objects expire
# But lazy loading doesn't work in Async


class Base(DeclarativeBase):
    pass


# def get_db():
#     with SessionLocal() as db:
#         yield db


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
