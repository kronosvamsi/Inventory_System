# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
from core.settings import settings
from sqlalchemy.ext.asyncio import(
    create_async_engine,
    async_sessionmaker,
    AsyncSession
)
from collections.abc import AsyncGenerator

engine = create_async_engine(url = settings.DATABASE_URL,echo= True)
SessionLocal = async_sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
   async with SessionLocal() as session:
    yield session

""" Db connection check """
# async with engine.connect() as conn:

#     print("Db connected successfully!")
#     engine.dispose()
