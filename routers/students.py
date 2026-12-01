from fastapi import APIRouter
from schemas import StudentIn

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@router.post("/")
def create_student(student: StudentIn):
    return {
        "message": "Student created successfully",
        "student": student
    }

@router.get("/{student_id}")
def get_student(student_id: int):
    if student_id == 101:
        return {
            "id": 101,
            "name": "Priya",
            "department": "AIML",
            "marks": 95
        }

    return {"message": "Student not found"}