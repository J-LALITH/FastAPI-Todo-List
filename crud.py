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

# UPDATED: Now accepts priority
def create_todo(title: str, priority: str = "medium"):
    with SessionLocal() as db:
        todo = Todo(
            title=title,
            priority=priority
        )
        db.add(todo)
        db.commit()
        db.refresh(todo)
        return todo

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