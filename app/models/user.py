# This file is User Model

# Represents the users table.

# Every row in this table represents one user.

from sqlalchemy import String, Integer

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.base import Base

class User(Base):

    # User Table

    __tablename__ = "users"

    # Primary Key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Username
    Username: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Email
    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    # Password

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )