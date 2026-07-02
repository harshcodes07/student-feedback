# main.py
# Entry point of the FastAPI application.
# Creates the app instance, includes the API router, and triggers
# database table creation when the server starts.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base

# Import models so SQLAlchemy registers them against Base before create_all runs.
# Without this import, Base has no knowledge of the Feedback table
# and create_all() would create nothing.
import models  # noqa: F401

from routes import router

# Create all tables in the database on startup (if they don't already exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Feedback Portal",
    version="1.0.0"
)

# Allow the frontend (plain HTML/JS files) to call this API without CORS errors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace * with your actual frontend URL
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all /feedback routes
app.include_router(router)


@app.get("/")
def root():
    """Health check endpoint."""
    return {"message": "Student Feedback Portal API is running"}
