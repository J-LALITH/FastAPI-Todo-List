from datetime import date, timedelta

from fastapi import FastAPI, Form, Request, status, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from crud import (
    create_todo,
    delete_todo,
    get_todos,
    toggle_todo,
    update_due_date,
    get_upcoming_todos,
    get_overdue_todos,
)

from database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="DailyList - Todo App", version="1.1.0")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


def parse_due_date(value: str):
    if not value:
        return None

    try:
        return date.fromisoformat(value)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid date. Use YYYY-MM-DD format."
        )


@app.get("/")
def home(request: Request, filter_by: str = "all"):

    if filter_by not in {"all", "active", "completed"}:
        filter_by = "all"

    todos = get_todos(filter_by)
    all_todos = get_todos("all")

    completed_count = sum(todo.completed for todo in all_todos)

    today = date.today()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "todos": todos,
            "filter_by": filter_by,
            "total": len(all_todos),
            "completed": completed_count,
            "today": today,
            "upcoming_end": today + timedelta(days=7),
        },
    )


@app.post("/todos")
def add_todo(
    title: str = Form(...),
    due_date: str = Form("")
):

    title = title.strip()
    parsed_date = parse_due_date(due_date)

    if title:
        create_todo(title, parsed_date)

    return RedirectResponse(
        "/", status_code=status.HTTP_303_SEE_OTHER
    )


@app.post("/todos/{todo_id}/due-date")
def change_due_date(
    todo_id: int,
    due_date: str = Form("")
):

    parsed_date = parse_due_date(due_date)

    todo = update_due_date(todo_id, parsed_date)

    if todo is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return RedirectResponse(
        "/", status_code=status.HTTP_303_SEE_OTHER
    )


@app.get("/todos/upcoming")
def upcoming_deadlines():

    todos = get_upcoming_todos()

    return [
        {
            "id": todo.id,
            "title": todo.title,
            "due_date": todo.due_date.isoformat(),
            "completed": todo.completed,
        }
        for todo in todos
    ]


@app.get("/todos/overdue")
def overdue_deadlines():

    todos = get_overdue_todos()

    return [
        {
            "id": todo.id,
            "title": todo.title,
            "due_date": todo.due_date.isoformat(),
            "completed": todo.completed,
        }
        for todo in todos
    ]


@app.post("/todos/{todo_id}/toggle")
def change_todo_status(todo_id: int):

    toggle_todo(todo_id)

    return RedirectResponse(
        "/", status_code=status.HTTP_303_SEE_OTHER
    )


@app.post("/todos/{todo_id}/delete")
def remove_todo(todo_id: int):

    delete_todo(todo_id)

    return RedirectResponse(
        "/", status_code=status.HTTP_303_SEE_OTHER
    )