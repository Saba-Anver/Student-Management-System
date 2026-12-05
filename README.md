# Student Management System

A simple web-based Student Management System built with Python, FastAPI and SQLite.
This project is used to practise an automated DevOps workflow (Git, CI, Docker, Terraform, Ansible and deployment) for the DevOps (SEN-429) course.

## Features

- Add a student
- View all students
- Update student information
- Delete a student

## Tech Stack

- Python 3
- FastAPI (web framework)
- Uvicorn (web server)
- SQLite (database)
- Pytest (testing)

## Project Structure

```
student-management/
├── app/
│   ├── __init__.py
│   └── main.py          # API endpoints and database logic
├── tests/
│   └── test_main.py     # Automated tests
├── requirements.txt     # Python dependencies
└── README.md
```

## Setup

```bash
git clone https://github.com/Saba-Anver/Student-Management-System
cd student-management-system
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs in a browser to try all endpoints.

The database file location can be changed with the `DB_PATH` environment variable
(default: `students.db`).

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /students | Add a student |
| GET | /students | View all students |
| PUT | /students/{id} | Update a student |
| DELETE | /students/{id} | Delete a student |

## Test

```bash
python -m pytest -v
```

## Branching

- `main` - stable code
- `development` - integration branch
- `feature/*` - work on individual features