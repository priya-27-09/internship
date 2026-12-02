from fastapi.testclient import TestClient
from day7_main import app
from database import create_tables

client = TestClient(app)


def setup_function():
    create_tables()


def test_create_student():
    response = client.post(
        "/students/",
        json={"name": "Priya", "department": "AIML", "marks": 95}
    )
    assert response.status_code == 200
    assert response.json()["name"] == "Priya"


def test_get_students():
    client.post(
        "/students/",
        json={"name": "Priya", "department": "AIML", "marks": 95}
    )
    response = client.get("/students/")
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_get_student_by_id():
    created = client.post(
        "/students/",
        json={"name": "Priya", "department": "AIML", "marks": 95}
    )
    student_id = created.json()["id"]

    response = client.get(f"/students/{student_id}")
    assert response.status_code == 200
    assert response.json()["id"] == student_id


def test_student_not_found():
    response = client.get("/students/999999")
    assert response.status_code == 404


def test_student_validation_error():
    response = client.post(
        "/students/",
        json={"name": "P", "department": "AIML", "marks": 95}
    )
    assert response.status_code == 422