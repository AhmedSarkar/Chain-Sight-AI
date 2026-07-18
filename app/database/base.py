# Every database table in our project will inherit from this Base class.

# SQLAlchemy uses it to create tables.

from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):

    pass