import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

print("=" * 60)
print("TRAINING AI MODEL")
print("=" * 60)

# ------------------------------------
# Load Dataset
# ------------------------------------

df = pd.read_csv("dataset/training_dataset.csv")

print("Dataset Shape :", df.shape)

# ------------------------------------
# Features & Labels
# ------------------------------------

X = df.drop("label", axis=1)
y = df["label"]

# ------------------------------------
# Train/Test Split
# ------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ------------------------------------
# Random Forest
# ------------------------------------

print("\nTraining Random Forest...\n")

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# ------------------------------------
# Evaluation
# ------------------------------------

prediction = model.predict(X_test)

accuracy = accuracy_score(y_test, prediction)

print("=" * 60)
print("RESULT")
print("=" * 60)

print(f"\nAccuracy : {accuracy*100:.2f}%\n")

print(classification_report(y_test, prediction))

print("Confusion Matrix\n")

print(confusion_matrix(y_test, prediction))

# ------------------------------------
# Feature Importance
# ------------------------------------

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 15 Features\n")
print(importance.head(15))

# ------------------------------------
# Save Model
# ------------------------------------

os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/final_model.pkl")
joblib.dump(list(X.columns), "model/feature_names.pkl")

print("\nModel Saved Successfully!")
print("model/final_model.pkl")
print("model/feature_names.pkl")
