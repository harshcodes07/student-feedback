# models.py
# Defines the SQLAlchemy ORM model for the Feedback entity.
# This class maps directly to the "feedback" table in the PostgreSQL database.
# SQLAlchemy uses this to create the table and query/insert rows.

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base


class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), nullable=False)
    course = Column(String(100), nullable=False)
    rating = Column(Integer, nullable=False)          # Expected value: 1 to 5
    comments = Column(Text, nullable=True)            # Optional field
    created_at = Column(DateTime, default=datetime.utcnow)
