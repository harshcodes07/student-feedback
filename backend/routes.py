# routes.py
# Defines all API route handlers using FastAPI's APIRouter.
# Each route delegates to crud.py for database work and returns
# a response shaped by the schemas in schemas.py.
#
# Endpoints:
#   POST   /feedback         -> submit new feedback
#   GET    /feedback         -> retrieve all feedback
#   GET    /feedback/{id}    -> retrieve a single feedback entry
#   PUT    /feedback/{id}    -> update a feedback entry
#   DELETE /feedback/{id}    -> delete a feedback entry

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas import FeedbackCreate, FeedbackUpdate, FeedbackResponse
import crud

router = APIRouter(prefix="/feedback", tags=["Feedback"])


@router.post("/", response_model=FeedbackResponse, status_code=201)
def submit_feedback(payload: FeedbackCreate, db: Session = Depends(get_db)):
    """Submit new feedback for a course."""
    try:
        return crud.create_feedback(db, payload)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=list[FeedbackResponse])
def list_all_feedback(db: Session = Depends(get_db)):
    """Retrieve all feedback entries, newest first."""
    try:
        return crud.fetch_all_feedback(db)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{feedback_id}", response_model=FeedbackResponse)
def get_feedback(feedback_id: int, db: Session = Depends(get_db)):
    """Retrieve a single feedback entry by its id."""
    try:
        feedback = crud.fetch_feedback_by_id(db, feedback_id)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    if feedback is None:
        raise HTTPException(status_code=404, detail=f"Feedback with id {feedback_id} not found.")
    return feedback


@router.put("/{feedback_id}", response_model=FeedbackResponse)
def edit_feedback(feedback_id: int, payload: FeedbackUpdate, db: Session = Depends(get_db)):
    """Partially update an existing feedback entry. Only provided fields are changed."""
    try:
        feedback = crud.update_feedback(db, feedback_id, payload)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    if feedback is None:
        raise HTTPException(status_code=404, detail=f"Feedback with id {feedback_id} not found.")
    return feedback


@router.delete("/{feedback_id}", response_model=FeedbackResponse)
def remove_feedback(feedback_id: int, db: Session = Depends(get_db)):
    """Delete a feedback entry by its id. Returns the deleted record."""
    try:
        feedback = crud.delete_feedback(db, feedback_id)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    if feedback is None:
        raise HTTPException(status_code=404, detail=f"Feedback with id {feedback_id} not found.")
    return feedback
