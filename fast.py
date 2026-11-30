from fastapi import FastAPI
from pydantic import BaseModel
import csv
app = FastAPI()
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/health")
def health():
    return {"status": "healthy"}
@app.get("/students/{id}")
def get_student(id: int):
    return {
        "student_id": id,
        "name": "Priya",
        "department": "AIML"
    }
@app.get("/students")
def get_students(dept: str = "AIML"):
    students = []

    with open("clean.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            department = row.get("dept") or row.get("department")

            if department and department.upper() == dept.upper():
                students.append(row)

    return {
        "department": dept,
        "students": students
    }
@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message.lower()

    if "hello" in user_message or "hi" in user_message:
        reply = "Hello! How can I help you?"
    elif "name" in user_message:
        reply = "I am a Python chatbot."
    elif "bye" in user_message:
        reply = "Goodbye! Have a nice day."
    else:
        reply = "Sorry, I don't understand."

    return {"reply": reply}