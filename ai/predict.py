import joblib
import pandas as pd

from services.feature_extractor import extract_features

# -----------------------------
# Load Model
# -----------------------------

model = joblib.load("model/final_model.pkl")
feature_names = joblib.load("model/feature_names.pkl")

# -----------------------------
# Predict Function
# -----------------------------

def predict_url(url):

    features = extract_features(url)

    X = pd.DataFrame([features])

    X = X[feature_names]

    prediction = model.predict(X)[0]

    probabilities = model.predict_proba(X)[0]

    confidence = max(probabilities) * 100

    return prediction, confidence, probabilities


# -----------------------------
# Test
# -----------------------------

if __name__ == "__main__":

    url = input("Enter URL: ")

    prediction, confidence, probabilities = predict_url(url)

    print("\n" + "=" * 30)
    print("Prediction")
    print("=" * 30)

    print("Result     :", prediction)
    print(f"Confidence : {confidence:.2f}%")

    print("\nProbabilities")

    for label, prob in zip(model.classes_, probabilities):
        print(f"{label:10}: {prob*100:.2f}%")