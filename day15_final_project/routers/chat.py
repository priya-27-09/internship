
from fastapi import APIRouter, HTTPException

from schemas import ChatRequest, ChatResponse
from services.retriever import answer_question
from db import save_chat, get_history

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    result = answer_question(question)

    save_chat(question, result["answer"])

    return result


@router.get("/history")
def history():
    return get_history()
