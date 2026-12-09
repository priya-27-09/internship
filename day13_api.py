from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
import os
import sqlite3
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()

DATABASE_NAME = "day7.db"

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer clearly and politely.
Keep answers simple and easy to understand.
"""

client = None


def save_chat_message(session_id, role, message):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO messages (session_id, message) VALUES (?, ?)",
        (session_id, f"{role}: {message}")
    )
    conn.commit()
    conn.close()


def get_chat_history(session_id):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT message FROM messages WHERE session_id = ? ORDER BY id DESC LIMIT 10",
        (session_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [row[0] for row in reversed(rows)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    global client

    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        client = genai.Client(api_key=api_key)

    yield

    if client:
        client.close()


app = FastAPI(
    title="Day 13 - AI Chatbot API",
    version="1.0.0",
    lifespan=lifespan
)


class ChatInput(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=5000)


@app.get("/")
def home():
    return {"message": "Day 13 AI Chatbot API is running"}


@app.post("/chat")
def chat(data: ChatInput):
    save_chat_message(data.session_id, "User", data.message)

    history = get_chat_history(data.session_id)

    contents = []
    for item in history:
        if item.startswith("User: "):
            contents.append({
                "role": "user",
                "parts": [{"text": item[6:]}]
            })
        elif item.startswith("Assistant: "):
            contents.append({
                "role": "model",
                "parts": [{"text": item[11:]}]
            })

    try:
        if client is None:
            raise RuntimeError("Gemini API key not configured")

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=300
            )
        )

        answer = response.text or "No response generated."

    except Exception as e:
        print("Gemini API Error:", repr(e))
        answer = (
            "Gemini is temporarily unavailable. "
            "I am using rule-based fallback mode."
        )

    save_chat_message(data.session_id, "Assistant", answer)

    return {
        "session_id": data.session_id,
        "reply": answer,
        "history_count": len(history)
    }

@app.post("/chat/stream")
def chat_stream(data: ChatInput):
    save_chat_message(data.session_id, "User", data.message)

    history = get_chat_history(data.session_id)

    contents = []
    for item in history:
        if item.startswith("User: "):
            contents.append({
                "role": "user",
                "parts": [{"text": item[6:]}]
            })
        elif item.startswith("Assistant: "):
            contents.append({
                "role": "model",
                "parts": [{"text": item[11:]}]
            })

    def generate():
        full_answer = ""

        try:
            if client is None:
                raise RuntimeError("Gemini API key not configured")

            stream = client.models.generate_content_stream(
                model="gemini-3.8-flash",
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.7,
                    max_output_tokens=300
                )
            )

            for chunk in stream:
                if chunk.text:
                    full_answer += chunk.text
                    yield chunk.text

        except Exception as e:
            print("Gemini Streaming Error:", repr(e))
            if not full_answer:
                full_answer = (
                    "Gemini is temporarily unavailable. "
                    "I am using rule-based fallback mode."
                )
                yield full_answer

        if full_answer:
            save_chat_message(
                data.session_id, "Assistant", full_answer
            )

    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )
@app.get("/chat-ui")
def chat_ui():
    return FileResponse("chat.html")