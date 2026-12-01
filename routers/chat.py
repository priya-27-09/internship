from fastapi import APIRouter
from schemas import ChatRequest, ChatResponse

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

sessions = {}

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    message = request.message.lower()

    if "hello" in message or "hi" in message:
        reply = "Hello! How can I help you?"
    elif "name" in message:
        reply = "I am a Python chatbot."
    elif "bye" in message:
        reply = "Goodbye!"
    else:
        reply = "Sorry, I don't understand."

    if request.session_id not in sessions:
        sessions[request.session_id] = []

    sessions[request.session_id].append(
        f"You: {request.message}"
    )
    sessions[request.session_id].append(
        f"Bot: {reply}"
    )

    return {
        "reply": reply,
        "history": sessions[request.session_id]
    }


@router.get("/history/{session_id}")
def get_history(session_id: str):
    return {
        "session_id": session_id,
        "history": sessions.get(session_id, [])
    }


@router.delete("/history/{session_id}")
def delete_history(session_id: str):
    sessions.pop(session_id, None)

    return {
        "message": "Chat history deleted"
    }