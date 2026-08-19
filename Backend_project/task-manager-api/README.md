# Task Manager API

A ready-to-run REST API for managing users and tasks, built with FastAPI, SQLAlchemy, PostgreSQL, and Pydantic.

## Setup

Requirements: Python 3.11+ and PostgreSQL.

```powershell
cd task-manager-api
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Create a PostgreSQL database named `task_manager`, then update `DATABASE_URL` in `.env` if needed. Create the tables with:

```powershell
python -c "from app.database import create_tables; create_tables()"
```

Start the server:

```powershell
uvicorn app.main:app --reload
```

Interactive Swagger documentation is available at <http://127.0.0.1:8000/docs>.

## Tests

```powershell
pytest
```

The tests use an isolated in-memory SQLite database and do not require PostgreSQL to be running.

## API Examples

Set a reusable base URL in PowerShell:

```powershell
$base = "http://127.0.0.1:8000"
```

Create a user:

```powershell
curl.exe -X POST "$base/users" -H "Content-Type: application/json" -d '{"name":"Ada Lovelace","email":"ada@example.com"}'
```

List users with pagination:

```powershell
curl.exe "$base/users?limit=20&offset=0"
```

Get one user:

```powershell
curl.exe "$base/users/1"
```

Create a task for user 1:

```powershell
curl.exe -X POST "$base/tasks" -H "Content-Type: application/json" -d '{"title":"Write tests","description":"Cover the API","status":"todo","user_id":1}'
```

List tasks with filters and pagination:

```powershell
curl.exe "$base/tasks?status=todo&user_id=1&limit=20&offset=0"
```

Get one task:

```powershell
curl.exe "$base/tasks/1"
```

Update a task:

```powershell
curl.exe -X PUT "$base/tasks/1" -H "Content-Type: application/json" -d '{"title":"Ship API","status":"done"}'
```

Delete a task:

```powershell
curl.exe -i -X DELETE "$base/tasks/1"
```
