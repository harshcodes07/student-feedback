# Student Feedback Portal

A feedback web application that allows students to submit feedback for their courses. Built with a FastAPI backend, PostgreSQL database (Supabase), and a plain HTML, CSS & JavaScript frontend.

---

## Features

- Submit feedback with student name, course, star rating, and optional comments
- View all submitted feedback entries on the same page
- Interactive 5-star rating selector
- Form validation with inline error messages
- Success and error alert banners
- Fully responsive layout

---

## Tech Stack

| Layer     | Technology                        |
|-----------|-----------------------------------|
| Frontend  | HTML, CSS, JavaScript             |
| Backend   | FastAPI (Python)                  |
| ORM       | SQLAlchemy                        |
| Database  | PostgreSQL via Supabase              |
| Validation| Pydantic                          |
| Server    | Uvicorn                           |

---

## Project Structure

```
student-feedback-portal/
│
├── backend/
│   ├── main.py            # App entry point — registers router, creates DB tables
│   ├── database.py        # DB engine, session factory, Base, get_db() dependency
│   ├── models.py          # SQLAlchemy Feedback model (maps to the feedback table)
│   ├── schemas.py         # Pydantic schemas: FeedbackCreate, FeedbackUpdate, FeedbackResponse
│   ├── crud.py            # Database operations: create, read, update, delete
│   ├── routes.py          # API route handlers for all /feedback endpoints
│   ├── requirements.txt   # Python dependencies
│   ├── .env               # Your local environment variables (not committed to git)
│   ├── .env.example       # Template showing required environment variables
│   └── .gitignore         # Excludes .env, __pycache__, venv from git
│
└── frontend/
    ├── index.html         # Feedback form + feedback list on one page
    ├── style.css          # All styles for the frontend
    └── app.js             # Fetch API calls, star rating, form validation, rendering
```

---

## Database Schema

Table name: `feedback`

| Column       | Type         | Constraints              |
|--------------|--------------|--------------------------|
| id           | Integer      | Primary key, auto-increment |
| student_name | String(100)  | Not null                 |
| course       | String(100)  | Not null                 |
| rating       | Integer      | Not null, value 1–5      |
| comments     | Text         | Nullable (optional)      |
| created_at   | DateTime     | Auto-set on insert       |

---

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint            | Description                        |
|--------|---------------------|------------------------------------|
| GET    | `/`                 | Health check                       |
| POST   | `/feedback/`        | Submit new feedback                |
| GET    | `/feedback/`        | Get all feedback (newest first)    |
| GET    | `/feedback/{id}`    | Get a single feedback entry by id  |
| PUT    | `/feedback/{id}`    | Update a feedback entry            |
| DELETE | `/feedback/{id}`    | Delete a feedback entry            |

Interactive API docs are available at `http://127.0.0.1:8000/docs` once the server is running.

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- A [Supabase](https://supabase.com) account with a project created
- A modern web browser

---

### Step 1 — Get Your Supabase Connection String

1. Go to [https://supabase.com](https://supabase.com) and open your project
2. Navigate to **Project Settings → Database**
3. Under **Connection string**, select **URI** mode
4. Copy the connection string — it looks like:
   ```
   postgresql://postgres:[YOUR-PASSWORD]@db.xxxxxxxxxxxx.supabase.co:5432/postgres
   ```

---

### Step 2 — Clone the Project

```bash
git clone <your-repo-url>
cd student-feedback-portal
```

---

### Step 3 — Set Up the Backend

Navigate into the backend folder:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
# Create
python -m venv venv

# Activate (Windows CMD)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your `.env` file:

```bash
copy .env.example .env
```

Open `.env` and replace the placeholder with your actual Supabase connection string:

```
DATABASE_URL=postgresql://postgres:[YOUR-PASSWORD]@db.xxxxxxxxxxxx.supabase.co:5432/postgres
```

---

### Step 4 — Run the Backend Server

```bash
uvicorn main:app --reload
```

You should see:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

The `feedback` table will be created automatically in your Supabase database on first run.

---

### Step 5 — Open the Frontend

Open the frontend in your browser:

```
frontend/index.html
```

You can do this by double-clicking the file in your file explorer, or right-clicking it and choosing **Open with → Browser**.

The app will connect to the backend running at `http://127.0.0.1:8000`.

---

## Using the App

1. Fill in your **Student Name** and **Course**
2. Click a star to set your **Rating** (1–5)
3. Optionally add **Comments**
4. Click **Submit Feedback**
5. Your entry will appear in the **All Feedback** section below

---

## Development Notes

- The backend auto-creates the `feedback` table on startup using `Base.metadata.create_all()` — no manual migration needed
- CORS is configured to allow all origins (`*`) for local development. Before deploying to production, replace `*` with your actual frontend URL in `main.py`
- The interactive Swagger UI at `/docs` lets you test all API endpoints without needing a separate tool like Postman

---

## Common Issues

**`Could not load feedback` error on the frontend**
- Make sure the backend server is running (`uvicorn main:app --reload`)
- Check that the server is on `http://127.0.0.1:8000`

**`sqlalchemy.exc.OperationalError` on startup**
- Your `DATABASE_URL` in `.env` is incorrect or missing
- Check your Supabase connection string for typos, especially the password

**`ModuleNotFoundError`**
- Make sure your virtual environment is activated before running `uvicorn`
- Re-run `pip install -r requirements.txt`
