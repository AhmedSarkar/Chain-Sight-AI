from fastapi import APIRouter

from app.schemas.prediction_schema import PredictionRequest

from app.ml.predictor import predict

router = APIRouter(
    prefix="/prediction",
    tags=["Prediction"]
)


@router.post("/predict-demand")
def predict_demand(request: PredictionRequest):

    return predict(request.model_dump())