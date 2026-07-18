from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")

class Settings:

    # Application information
    APP_NAME = os.getenv("APP_NAME")
    APP_VERSION = os.getenv("APP_VERSION")

    #Database configuration
    DATABASE_HOST = os.getenv("DATABASE_HOST")
    DATABASE_PORT = os.getenv("DATABASE_PORT")
    DATABASE_NAME = os.getenv("DATABASE_NAME")
    DATABASE_USER = os.getenv("DATABASE_USER")
    DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")

    # Security
    SECRET_KEY = os.getenv("SECRET_KEY")

print("HOST:", Settings.DATABASE_HOST)
print("PORT:", Settings.DATABASE_PORT)
print("NAME:", Settings.DATABASE_NAME)
print("USER:", Settings.DATABASE_USER)
print("PASSWORD:", Settings.DATABASE_PASSWORD)

Settings = Settings()
