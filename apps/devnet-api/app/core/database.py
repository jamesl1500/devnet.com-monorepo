"""Database connection and session management for the application."""
from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from app.core.config import settings

# Create the async engine for the database
engine = create_async_engine(settings.db_url, echo=False, future=True, pool_pre_ping=True, pool_size=10, max_overflow=20, pool_recycle=1800,)

AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Provide a database session for the request."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            raise e
        finally:     
            await session.close()
