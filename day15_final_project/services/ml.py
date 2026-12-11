
from pathlib import Path
import joblib
import numpy as np

ROOT_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = ROOT_DIR / "model.joblib"

model = joblib.load(MODEL_PATH)

SPECIES = {
    0: "Setosa",
    1: "Versicolor",
    2: "Virginica"
}


def predict_iris(
    sepal_length,
    sepal_width,
    petal_length,
    petal_width
):
    features = np.array([[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]])

    prediction = int(model.predict(features)[0])

    confidence = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(features)[0]
        confidence = round(float(max(probabilities)) * 100, 2)

    return {
        "prediction": prediction,
        "species": SPECIES.get(prediction, "Unknown"),
        "confidence": confidence
    }
