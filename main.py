from fastapi import FastAPI, Form, Request, status
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from crud import create_todo, delete_todo, get_todos, toggle_todo
from database import Base, engine

Base.metadata.create_all(bind=engine)# Developed by developer1 

app = FastAPI(title="DailyList - Todo App", version="1.0.0")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request, filter_by: str = "all"):
    if filter_by not in {"all", "active", "completed"}:
        filter_by = "all"

    todos = get_todos(filter_by)
    all_todos = get_todos("all")
    completed_count = sum(todo.completed for todo in all_todos)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "todos": todos,
            "filter_by": filter_by,
            "total": len(all_todos),
            "completed": completed_count,
        },
    )



@app.post("/todos")
def add_todo(
    title: str = Form(...),
    priority: str = Form("medium")
):
    title = title.strip()

    # Validate priority
    allowed_priorities = {"high", "medium", "low"}

    if priority not in allowed_priorities:
        priority = "medium"
    if title:
        create_todo(title, priority)
    return RedirectResponse(
        "/",
        status_code=status.HTTP_303_SEE_OTHER
    )

@app.post("/todos/{todo_id}/toggle")
def change_todo_status(todo_id: int):
    toggle_todo(todo_id)
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


@app.post("/todos/{todo_id}/delete")
def remove_todo(todo_id: int):
    delete_todo(todo_id)
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
