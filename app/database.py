import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

# Default = local development database only. Real secrets stay in .env
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+psycopg://idp:idp_password@localhost:5433/idp"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """Gives one database session per request, then closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
