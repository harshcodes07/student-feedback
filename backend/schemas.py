# schemas.py
# Defines Pydantic schemas used for request validation and response shaping.
# Pydantic ensures incoming data has the correct types and required fields
# before it ever reaches the database layer.
#
# Three schemas are defined:
#   - FeedbackCreate  : what the client sends in a POST request (no id or created_at)
#   - FeedbackUpdate  : what the client sends in a PUT request (all fields optional)
#   - FeedbackResponse: what the API returns (includes id and created_at)

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class FeedbackCreate(BaseModel):
    """Schema for incoming feedback submission from the client (POST)."""
    student_name: str = Field(..., min_length=1, max_length=100)
    course: str = Field(..., min_length=1, max_length=100)
    rating: int = Field(..., ge=1, le=5)   # Must be between 1 and 5
    comments: Optional[str] = None


class FeedbackUpdate(BaseModel):
    """
    Schema for updating an existing feedback entry (PUT).
    All fields are optional — only the fields provided will be updated.
    """
    student_name: Optional[str] = Field(None, min_length=1, max_length=100)
    course: Optional[str] = Field(None, min_length=1, max_length=100)
    rating: Optional[int] = Field(None, ge=1, le=5)
    comments: Optional[str] = None


class FeedbackResponse(BaseModel):
    """Schema for outgoing feedback data returned by the API."""
    id: int
    student_name: str
    course: str
    rating: int
    comments: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}  # Allows reading from SQLAlchemy model instances
