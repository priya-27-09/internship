
import re
import string
import joblib

from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Load saved model
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.spam_data = joblib.load("day12_spam_model.joblib")
    yield

app = FastAPI(
    title="SMS Spam Classification API",
    description="Classifies SMS messages as HAM or SPAM",
    version="1.0.0",
    lifespan=lifespan
)

# Input validation
class MessageInput(BaseModel):
    message: str = Field(min_length=1, max_length=5000)

# Text cleaning
def clean_text(text):
    text = text.lower()
    text = re.sub(r"\d+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()
    return text

# Home endpoint
@app.get("/")
def home():
    return {"message": "SMS Spam Classification API is running"}

# Classification endpoint
@app.post("/classify-text")
def classify_text(data: MessageInput):
    spam_data = app.state.spam_data

    cleaned = clean_text(data.message)
    features = spam_data["vectorizer"].transform([cleaned])

    prediction = spam_data["model"].predict(features)[0]
    probabilities = spam_data["model"].predict_proba(features)[0]

    label = "SPAM" if prediction == 1 else "HAM"
    confidence = float(max(probabilities)) * 100

    return {
        "message": data.message,
        "prediction": label,
        "confidence": round(confidence, 2)
    }
