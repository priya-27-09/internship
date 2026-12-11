
from fastapi import APIRouter

from schemas import PredictionRequest, PredictionResponse
from services.ml import predict_iris

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    result = predict_iris(
        request.sepal_length,
        request.sepal_width,
        request.petal_length,
        request.petal_width
    )

    return result
