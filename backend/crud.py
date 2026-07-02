# crud.py
# Database access layer for the Feedback entity.
# All direct database operations live here, keeping route handlers clean.
# Each function accepts a SQLAlchemy Session and returns typed results.
# Errors are raised as exceptions so the caller (routes.py) can handle them.

import logging
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from models import Feedback
from schemas import FeedbackCreate, FeedbackUpdate

# Module-level logger — logs errors without printing to stdout
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Create
# ---------------------------------------------------------------------------

def create_feedback(db: Session, payload: FeedbackCreate) -> Feedback:
    """
    Insert a new feedback record into the database.

    Args:
        db:      Active SQLAlchemy session.
        payload: Validated data from the request body.

    Returns:
        The newly created Feedback row, including its generated id and created_at.

    Raises:
        RuntimeError: If the database operation fails.
    """
    new_feedback = Feedback(
        student_name=payload.student_name,
        course=payload.course,
        rating=payload.rating,
        comments=payload.comments,
    )
    try:
        db.add(new_feedback)
        db.commit()
        db.refresh(new_feedback)  # Populates id and created_at from the DB
        return new_feedback
    except SQLAlchemyError as e:
        db.rollback()
        logger.error("Failed to create feedback: %s", e)
        raise RuntimeError("Could not save feedback. Please try again.") from e


# ---------------------------------------------------------------------------
# Read
# ---------------------------------------------------------------------------

def fetch_all_feedback(db: Session) -> list[Feedback]:
    """
    Retrieve all feedback records, ordered newest first.

    Args:
        db: Active SQLAlchemy session.

    Returns:
        List of Feedback rows. Returns an empty list if none exist.

    Raises:
        RuntimeError: If the database query fails.
    """
    try:
        return db.query(Feedback).order_by(Feedback.created_at.desc()).all()
    except SQLAlchemyError as e:
        logger.error("Failed to fetch all feedback: %s", e)
        raise RuntimeError("Could not retrieve feedback records.") from e


def fetch_feedback_by_id(db: Session, feedback_id: int) -> Feedback | None:
    """
    Retrieve a single feedback record by its primary key.

    Args:
        db:          Active SQLAlchemy session.
        feedback_id: The id of the feedback to retrieve.

    Returns:
        The matching Feedback row, or None if no record exists with that id.

    Raises:
        RuntimeError: If the database query fails.
    """
    try:
        return db.query(Feedback).filter(Feedback.id == feedback_id).first()
    except SQLAlchemyError as e:
        logger.error("Failed to fetch feedback with id %d: %s", feedback_id, e)
        raise RuntimeError(f"Could not retrieve feedback with id {feedback_id}.") from e


# ---------------------------------------------------------------------------
# Update
# ---------------------------------------------------------------------------

def update_feedback(
    db: Session,
    feedback_id: int,
    payload: FeedbackUpdate,
) -> Feedback | None:
    """
    Partially update an existing feedback record.
    Only the fields included in the request body are changed.

    Args:
        db:          Active SQLAlchemy session.
        feedback_id: The id of the feedback to update.
        payload:     Fields to update (all optional).

    Returns:
        The updated Feedback row, or None if no record exists with that id.

    Raises:
        RuntimeError: If the database operation fails.
    """
    existing = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if existing is None:
        return None

    # exclude_unset=True ensures fields absent from the request are not overwritten
    changes = payload.model_dump(exclude_unset=True)

    if not changes:
        return existing  # Nothing to update — return as-is

    try:
        for field, value in changes.items():
            setattr(existing, field, value)
        db.commit()
        db.refresh(existing)
        return existing
    except SQLAlchemyError as e:
        db.rollback()
        logger.error("Failed to update feedback with id %d: %s", feedback_id, e)
        raise RuntimeError(f"Could not update feedback with id {feedback_id}.") from e


# ---------------------------------------------------------------------------
# Delete
# ---------------------------------------------------------------------------

def delete_feedback(db: Session, feedback_id: int) -> Feedback | None:
    """
    Delete a feedback record by its primary key.

    Args:
        db:          Active SQLAlchemy session.
        feedback_id: The id of the feedback to delete.

    Returns:
        The deleted Feedback row (snapshot before deletion), or None if not found.

    Raises:
        RuntimeError: If the database operation fails.
    """
    existing = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if existing is None:
        return None

    try:
        db.delete(existing)
        db.commit()
        return existing  # Return the deleted record so the caller can confirm what was removed
    except SQLAlchemyError as e:
        db.rollback()
        logger.error("Failed to delete feedback with id %d: %s", feedback_id, e)
        raise RuntimeError(f"Could not delete feedback with id {feedback_id}.") from e
