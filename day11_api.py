from contextlib import asynccontextmanager

import joblib
import pandas as pd
from fastapi import FastAPI, Request
from pydantic import BaseModel, Field


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = joblib.load("model.joblib")
    yield


app = FastAPI(
    title="Iris Classification API",
    version="1.0.0",
    lifespan=lifespan
)


class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


@app.get("/")
def home():
    return {"message": "Iris Classification API is running"}


@app.post("/predict")
def predict(data: IrisInput, request: Request):
    features = pd.DataFrame(
        [[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)"
        ]
    )

    model = request.app.state.model
    prediction = int(model.predict(features)[0])
    confidence = float(model.predict_proba(features)[0].max())

    return {
        "prediction": prediction,
        "species": ["setosa", "versicolor", "virginica"][prediction],
        "confidence": round(confidence, 4),
        "model_version": "1.0.0"
    }