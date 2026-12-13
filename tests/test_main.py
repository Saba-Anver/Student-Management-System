import pytest
from fastapi.testclient import TestClient
from app import main


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Use a fresh temporary database for every test
    monkeypatch.setattr(main, "DB_PATH", str(tmp_path / "test.db"))
    return TestClient(main.app)


STUDENT = {"name": "Ali", "email": "ali@mail.com", "course": "SE"}


def test_add_student(client):
    response = client.post("/students", json=STUDENT)
    assert response.status_code == 201
    assert response.json()["name"] == "Ali"


def test_list_students(client):
    client.post("/students", json=STUDENT)
    response = client.get("/students")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_student(client):
    student_id = client.post("/students", json=STUDENT).json()["id"]
    changed = {"name": "Ali Khan", "email": "ali@mail.com", "course": "CS"}
    response = client.put(f"/students/{student_id}", json=changed)
    assert response.status_code == 200
    assert response.json()["course"] == "CS"

def test_delete_student(client):
    student_id = client.post("/students", json=STUDENT).json()["id"]
    response = client.delete(f"/students/{student_id}")
    assert response.status_code == 200
    assert client.get("/students").json() == []
    
def test_delete_nonexisting_student(client):
    response = client.delete("/students/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Student not found"

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"