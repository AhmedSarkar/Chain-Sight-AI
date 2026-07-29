from app.ml.model_loader import model
from app.ml.preprocess import preprocess


def predict(data: dict):

    processed = preprocess(data)

    prediction = model.predict(processed)[0]

    recommendation = (
        "Reorder"
        if prediction > data["stock_quantity"]
        else "Sufficient"
    )

    return {
        "predicted_demand": round(float(prediction), 2),
        "current_stock": data["stock_quantity"],
        "recommendation": recommendation
    }