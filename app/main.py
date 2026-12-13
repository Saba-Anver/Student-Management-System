import os
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# app = FastAPI(title="Student Management System")
app = FastAPI(title="Student Management System", version="1.1.0")

DB_PATH = os.getenv("DB_PATH", "students.db")


class Student(BaseModel):
    name: str
    email: str
    course: str


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS students ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT, email TEXT, course TEXT)"
    )
    return conn


@app.post("/students", status_code=201)          # Create
def add_student(s: Student):
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
        (s.name, s.email, s.course),
    )
    conn.commit()
    return {"id": cur.lastrowid, **s.model_dump()}


@app.get("/students")                            # Read all
def list_students():
    rows = get_conn().execute("SELECT * FROM students").fetchall()
    return [dict(r) for r in rows]


@app.put("/students/{student_id}")               # Update
def update_student(student_id: int, s: Student):
    conn = get_conn()
    cur = conn.execute(
        "UPDATE students SET name=?, email=?, course=? WHERE id=?",
        (s.name, s.email, s.course, student_id),
    )
    conn.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"id": student_id, **s.model_dump()}


@app.delete("/students/{student_id}")            # Delete
def delete_student(student_id: int):
    conn = get_conn()
    cur = conn.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"deleted": student_id}


@app.get("/health")
def health():
    return {"status": "ok", "version": "1.1.0"}