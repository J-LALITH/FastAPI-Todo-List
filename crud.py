from datetime import date, timedelta

from sqlalchemy import select

from database import SessionLocal
from models import Todo


def get_todos(filter_by: str = "all"):
    with SessionLocal() as db:
        statement = select(Todo).order_by(Todo.created_at.desc())

        if filter_by == "active":
            statement = statement.where(Todo.completed.is_(False))

        elif filter_by == "completed":
            statement = statement.where(Todo.completed.is_(True))

        return list(db.scalars(statement).all())


def create_todo(title: str, due_date: date | None = None):
    with SessionLocal() as db:
        todo = Todo(
            title=title,
            due_date=due_date
        )

        db.add(todo)
        db.commit()
        db.refresh(todo)

        return todo


def update_due_date(todo_id: int, due_date: date | None):
    with SessionLocal() as db:
        todo = db.get(Todo, todo_id)

        if todo is not None:
            todo.due_date = due_date
            db.commit()
            db.refresh(todo)

        return todo


def get_upcoming_todos():
    today = date.today()
    next_seven_days = today + timedelta(days=7)

    with SessionLocal() as db:
        statement = (
            select(Todo)
            .where(
                Todo.due_date >= today,
                Todo.due_date <= next_seven_days
            )
            .order_by(Todo.due_date.asc())
        )

        return list(db.scalars(statement).all())


def get_overdue_todos():
    today = date.today()

    with SessionLocal() as db:
        statement = (
            select(Todo)
            .where(
                Todo.due_date <= today,
                Todo.completed.is_(False)
            )
            .order_by(Todo.due_date.asc())
        )

        return list(db.scalars(statement).all())


def toggle_todo(todo_id: int):
    with SessionLocal() as db:
        todo = db.get(Todo, todo_id)

        if todo is not None:
            todo.completed = not todo.completed
            db.commit()

        return todo


def delete_todo(todo_id: int):
    with SessionLocal() as db:
        todo = db.get(Todo, todo_id)

        if todo is not None:
            db.delete(todo)
            db.commit()
            return True

        return False