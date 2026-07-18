#This file creates the connection between FastAPI and PostgreSQL

from sqlalchemy import create_engine
from sqlalchemy import URL
from app.config.settings import Settings

DATABASE_URL = URL.create(
    drivername= "postgresql+psycopg2",
    username=Settings.DATABASE_USER,
    password=Settings.DATABASE_PASSWORD,
    host=Settings.DATABASE_HOST,
    port=int(Settings.DATABASE_PORT),
    database=Settings.DATABASE_NAME,
)


engine = create_engine(
    DATABASE_URL,
    echo = True,
    future=True
)