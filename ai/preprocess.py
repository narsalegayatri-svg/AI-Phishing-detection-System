import pandas as pd

from services.feature_extractor import extract_features

print("=" * 60)
print("PREPROCESSING DATASET")
print("=" * 60)

# ------------------------------------
# Load Dataset
# ------------------------------------

df = pd.read_csv("dataset/final_dataset.csv")

print("Original Shape :", df.shape)

# ------------------------------------
# Keep Required Columns
# ------------------------------------

df = df[["url", "label"]]
# Remove duplicates
df = df.drop_duplicates()
# Remove missing values
df = df.dropna()

print("Cleaned Shape :", df.shape)

# ------------------------------------
# Feature Extraction
# ------------------------------------

rows = []
failed = 0

for _, row in df.iterrows():

    try:
        features = extract_features(row["url"])

        features["label"] = row["label"]

        rows.append(features)

    except Exception:
        failed += 1
        continue

# ------------------------------------
# Save Training Dataset
# ------------------------------------

training_df = pd.DataFrame(rows)

print()
print("Successfully Processed :", len(training_df))
print("Failed URLs            :", failed)

training_df.to_csv(
    "dataset/training_dataset.csv",
    index=False
)

print()
print("Training Dataset Created Successfully")
print("Shape :", training_df.shape)

print()
print(training_df.head())