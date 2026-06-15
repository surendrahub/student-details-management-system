# DSA Student Management System

A minimal FastAPI project to manage students (add, list, delete) with a simple web UI.

## Features
- FastAPI backend with in-memory student store
- Responsive UI pages using Jinja2 templates
- API endpoints:
  - `GET /api/students` - list students
  - `POST /api/students` - add a student
  - `DELETE /api/students/{id}` - delete a student

## Run locally
1. (Optional) Create virtual environment and activate it:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# CMD
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
# Ensure Jinja2 is pinned below 3.1 to avoid TemplateResponse cache issues
pip install "Jinja2<3.1"
```

3. Start the server:

```bash
python -m uvicorn main:app --reload
```

4. Open the app:
- Home: http://127.0.0.1:8000
- Students UI: http://127.0.0.1:8000/students

## Notes
- This project uses an in-memory list for students; add persistence (SQLite/Postgres) for production.
- The templates are rendered via a Jinja2 Environment to avoid a known TemplateResponse caching error with Jinja2 3.1+.

## License
Add your preferred license.
