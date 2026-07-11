import joblib
import pandas as pd

from services.feature_extractor import extract_features

# Load trained model
model = joblib.load("model/final_model.pkl")


def predict_url(url):
    """
    Predict whether a URL is Safe or Phishing.
    """

    # Extract features
    features = extract_features(url)

    # Convert to DataFrame
    df = pd.DataFrame([features])

    # Predict class
    prediction = model.predict(df)[0]

    # Predict probabilities
    probabilities = model.predict_proba(df)[0]

    # Highest confidence
    confidence = round(max(probabilities) * 100, 2)

    return {
        "prediction": prediction,
        "confidence": confidence,
        "features": features
    }