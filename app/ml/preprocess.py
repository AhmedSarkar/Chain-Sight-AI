import pandas as pd

from app.ml.model_loader import model_features


def preprocess(data: dict):

    df = pd.DataFrame([data])

    df = pd.get_dummies(
        df,
        columns=[
            "order_status",
            "city",
            "country"
        ],
        drop_first=True
    )

    df = df.reindex(
        columns=model_features,
        fill_value=0
    )

    return df