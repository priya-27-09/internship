
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from db import create_table
from routers import chat, predict

app = FastAPI(
    title="Student Help AI Assistant",
    description="RAG Chatbot, ML Prediction and Chat History",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent

app.include_router(chat.router)
app.include_router(predict.router)

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "Student Help AI Assistant"
    }
