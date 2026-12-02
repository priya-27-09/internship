from fastapi import FastAPI
from database import create_tables
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Depends
from database import create_tables, get_db
import sqlite3
import logging
from fastapi import Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Day 7 - Student CRUD API")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield

app = FastAPI(
    title="Day 7 - Student CRUD API",
    lifespan=lifespan
)

@app.exception_handler(sqlite3.Error)
async def database_error_handler(request: Request, exc: sqlite3.Error):
    logger.exception("Database error occurred")

    return JSONResponse(
        status_code=500,
        content={"detail": "Database error. Please try again later."}
    )
@app.get("/")
def home():
    return {"message": "Day 7 Student CRUD API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
from fastapi import HTTPException
from pydantic import BaseModel, Field
from database import get_db_connection


class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    department: str
    marks: int = Field(ge=0, le=100)


@app.post("/students/")
def create_student(student: Student, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, department, marks) VALUES (?, ?, ?)",
        (student.name, student.department, student.marks)
    )

    conn.commit()
    return {"id": cursor.lastrowid, **student.model_dump()}
    logger.info("Student created successfully")


@app.get("/students/")
def get_students(conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    return [dict(row) for row in cursor.fetchall()]


@app.get("/students/{student_id}")
def get_student(student_id: int, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return dict(student)


@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: Student,
    conn: sqlite3.Connection = Depends(get_db)
):
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET name = ?, department = ?, marks = ? WHERE id = ?",
        (student.name, student.department, student.marks, student_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student updated successfully"}


@app.delete("/students/{student_id}")
def delete_student(student_id: int, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
class MessageIn(BaseModel):
    session_id: str
    message: str


@app.post("/messages/")
def save_message(data: MessageIn):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO messages (session_id, message) VALUES (?, ?)",
        (data.session_id, data.message)
    )

    conn.commit()
    message_id = cursor.lastrowid
    conn.close()

    return {"id": message_id, "message": "Message saved successfully"}


@app.get("/messages/{session_id}")
def get_messages(session_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM messages WHERE session_id = ?",
        (session_id,)
    )
    messages = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return messages