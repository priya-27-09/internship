
import sqlite3

import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found!")
    exit()

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer clearly and politely.
Keep answers simple and easy to understand.
"""

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents="Explain Artificial Intelligence in simple words.",
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=300
            )
        )

        print("\nGemini AI Response:")
        print(response.text)
        break

    except Exception as e:
        print(f"Attempt {attempt + 1} failed: {e}")

        if attempt < 2:
            wait_time = 2 ** (attempt + 1)
            print(f"Retrying after {wait_time} seconds...")
            time.sleep(wait_time)
        else:
            print("Gemini is temporarily unavailable.")
            print("Using rule-based fallback.")
            print("Hello! I am your AI chatbot. How can I help you?")

client.close()

# Conversation history
chat_history = []

def chat_with_gemini(user_message):
    chat_history.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=chat_history[-10:],
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=300
            )
        )

        answer = response.text

    except Exception:
        answer = "Gemini is unavailable. I am using fallback mode."

    chat_history.append({
        "role": "model",
        "parts": [{"text": answer}]
    })

    return answer


# Test conversation
print("\nChatbot:")
print(chat_with_gemini("What is Python?"))
print(chat_with_gemini("What are its applications?"))

DATABASE_NAME = "day7.db"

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
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT message FROM messages
        WHERE session_id = ?
        ORDER BY id DESC
        LIMIT 10
        """,
        (session_id,)
    )

    messages = [row["message"] for row in cursor.fetchall()]
    conn.close()

    return list(reversed(messages))


# Test database history
session_id = "day13_test"

save_chat_message(session_id, "User", "What is Python?")
save_chat_message(session_id, "Assistant", "Python is a programming language.")

print("\nChat History:")
for message in get_chat_history(session_id):
    print(message)

from fastapi import FastAPI
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager

class ChatInput(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=5000)


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="Day 13 - AI Chatbot API",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {"message": "Day 13 AI Chatbot API is running"}


@app.post("/chat")
def chat(data: ChatInput):
    # Save the current user message
    save_chat_message(data.session_id, "User", data.message)

    # Retrieve last 10 messages from SQLite
    history = get_chat_history(data.session_id)

    # Convert database history into Gemini conversation format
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

    # Save assistant response
    save_chat_message(data.session_id, "Assistant", answer)

    return {
        "session_id": data.session_id,
        "reply": answer,
        "history_count": len(history)
    }
