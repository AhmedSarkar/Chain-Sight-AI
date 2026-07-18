# This file creates a session
# Session represents one conversation between our application and PostgreSQL

from sqlalchemy.orm import sessionmaker
from app.database.database import engine

# Every API request will receive its own session.

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:

        db.close()