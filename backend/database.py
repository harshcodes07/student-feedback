# database.py
# Responsible for setting up the database connection.
# Creates the SQLAlchemy engine using the DATABASE_URL from the .env file,
# defines the SessionLocal factory used to open/close DB sessions,
# and provides the Base class that all models will inherit from.

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load environment variables from .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Create the SQLAlchemy engine that connects to PostgreSQL
engine = create_engine(DATABASE_URL)

# SessionLocal is a factory for creating new database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class that all ORM models will inherit from
Base = declarative_base()


def get_db():
    """
    Dependency function injected into route handlers.
    Opens a DB session for the duration of a request, then closes it.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
