from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from jinja2 import Environment, FileSystemLoader
from pydantic import BaseModel
import os
import traceback

app = FastAPI()

# Templates
templates_dir = "templates"
print(f"Templates directory exists: {os.path.exists(templates_dir)}")
if os.path.exists(templates_dir):
    print(f"Files in templates: {os.listdir(templates_dir)}")

templates = Jinja2Templates(directory=templates_dir)
# Use a Jinja2 Environment to render templates directly (avoid TemplateResponse caching issues)
jinja_env = Environment(loader=FileSystemLoader(templates_dir))


# In-memory students store (simple example for local development)
class Student(BaseModel):
    name: str
    age: int
    course: str
    grade: float
    email: str

students = []
_next_id = 1


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    try:
        tpl = jinja_env.get_template("index.html")
        html = tpl.render(total_students=len(students))
        return HTMLResponse(html)
    except Exception as e:
        traceback.print_exc()
        return HTMLResponse(f"Template error: {e}", status_code=500)


@app.get("/students", response_class=HTMLResponse)
def students_page(request: Request):
    try:
        tpl = jinja_env.get_template("students.html")
        html = tpl.render()
        return HTMLResponse(html)
    except Exception as e:
        traceback.print_exc()
        return HTMLResponse(f"Template error: {e}", status_code=500)


@app.get("/api/students")
def get_students():
    return {"students": students}


@app.post("/api/students", status_code=201)
def create_student(s: Student):
    global _next_id
    student = s.dict()
    student["id"] = _next_id
    _next_id += 1
    students.append(student)
    return student


@app.delete("/api/students/{student_id}")
def delete_student(student_id: int):
    for i, s in enumerate(students):
        if s.get("id") == student_id:
            students.pop(i)
            return {"detail": "deleted"}
    raise HTTPException(status_code=404, detail="Student not found")