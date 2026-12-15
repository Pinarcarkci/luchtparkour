import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Standaard een SQLite-bestand in de projectmap. Tests zetten hier een eigen database neer.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./luchtparkour.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """Geeft per request een databasesessie en sluit die daarna weer."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
