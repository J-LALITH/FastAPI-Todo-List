# DailyList — FastAPI Todo App

A simple, polished Todo website built with Python, FastAPI, SQLAlchemy, SQLite and Jinja2.

## Features
- Add tasks
- Mark tasks complete or active
- Delete tasks
- Filter all, active and completed tasks
- Task counts
- SQLite database created automatically

## Files
- `main.py` — FastAPI routes and HTML responses
- `database.py` — SQLite engine and SQLAlchemy base
- `models.py` — Todo database table
- `crud.py` — database create, read, update and delete operations
- `templates/index.html` — website structure and forms
- `static/style.css` — styling
- `requirements.txt` — Python dependencies

## Requirements
Python 3.10 or newer.

## Setup on Windows PowerShell

Open PowerShell in this project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If your organization's or Windows security policy blocks a command or file, do not disable security controls; investigate the block with the device administrator.

## Run

```powershell
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000.

API documentation: http://127.0.0.1:8000/docs

## Database

The app creates `todos.db` in the project directory automatically on first run. No separate database installation is required.
