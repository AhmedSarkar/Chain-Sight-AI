# Loads the trained machine learning model and
# the feature list used during training.

from pathlib import Path
import joblib


# Project Root Folder
BASE_DIR = Path(__file__).resolve().parent.parent.parent


# Path to trained model
MODEL_PATH = (
    BASE_DIR
    / "ml"
    / "models"
    / "random_forest_demand_forecasting.pkl"
)


# Path to feature list
FEATURES_PATH = (
    BASE_DIR
    / "ml"
    / "models"
    / "model_features.pkl"
)

# Load model
model = joblib.load(MODEL_PATH)


# Load feature names
model_features = joblib.load(FEATURES_PATH)