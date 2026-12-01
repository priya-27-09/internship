from fastapi import FastAPI
from schemas import StudentIn
from schemas import StudentIn, StudentOut
from fastapi import HTTPException
from routers import students
from routers import chat
import asyncio
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends
from config import APP_NAME, DEBUG, COLLEGE_NAME, DEPARTMENT
app = FastAPI(
    title="Day 6 API",
    description="Pydantic Validation and Routing",
    version="1.0"
)
app.include_router(students.router)
app.include_router(chat.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
@app.get("/")
def home():
    return {"message": "Day 6 API is running"}
@app.post("/students")
def create_student(student: StudentIn):
    return {
        "message": "Student created successfully",
        "student": student
    }
@app.get("/student/{student_id}", response_model=StudentOut)
def get_student(student_id: int):

    if student_id == 101:
        return {
            "id": 101,
            "name": "Priya",
            "department": "AIML",
            "marks": 95
        }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
@app.get("/async-demo")
async def async_demo():
    await asyncio.sleep(2)

    return {
        "message": "Async operation completed!"
    }

def common_info():
    return {
        "college": "Sri Shakthi",
        "department": "AIML"
    }

@app.get("/college")
def get_college(info: dict = Depends(common_info)):
    return info
@app.get("/settings")
def get_settings():
    return {
        "app_name": APP_NAME,
        "debug": DEBUG,
        "college": COLLEGE_NAME,
        "department": DEPARTMENT
    }