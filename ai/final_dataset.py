import re
import pandas as pd

print("=" * 60)
print("CREATING FINAL DATASET")
print("=" * 60)

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv("dataset/balanced_urls.csv")

print("Original Shape :", df.shape)

# -----------------------------------
# Rename Column
# -----------------------------------

df = df.rename(columns={"status": "label"})

# -----------------------------------
# Remove Missing Values
# -----------------------------------

df = df.dropna(subset=["url"])

# -----------------------------------
# Remove Duplicates
# -----------------------------------

df = df.drop_duplicates(subset=["url"])

# -----------------------------------
# Convert Labels
# -----------------------------------

df["label"] = df["label"].map({
    0: "Safe",
    1: "Phishing"
})

# -----------------------------------
# Remove Invalid URLs
# -----------------------------------

df = df[df["url"].str.len() > 5]

# -----------------------------------
# Remove Obviously Wrong SAFE URLs
# -----------------------------------

bad_keywords = [
    "paypal-login",
    "paypal-logins",
    "secure-paypal",
    "verify-paypal",
    "login-paypal",

    "bank-login",
    "bankofamerica",

    "verify-account",
    "confirm-account",
    "password-reset",
    "reset-password",

    "secure-login",
    "account-update",
    "update-account",

    "free-money",
    "giftcard",

    "webscr",
    "signin",

    ".ddns.",
    ".blogspot.",
]

removed = 0

clean_rows = []

for _, row in df.iterrows():

    url = str(row["url"]).lower()

    label = row["label"]

    remove = False

    if label == "Safe":

        for word in bad_keywords:

            if word in url:
                remove = True
                break

        if re.search(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", url):
            remove = True

    if remove:
        removed += 1
    else:
        clean_rows.append(row)

# -----------------------------------
# Create Final Dataset
# -----------------------------------

final_df = pd.DataFrame(clean_rows)

print("\nRemoved Suspicious Safe URLs :", removed)

print("Final Shape :", final_df.shape)

print("\nClass Distribution\n")

print(final_df["label"].value_counts())

# -----------------------------------
# Save
# -----------------------------------

final_df.to_csv(
    "dataset/final_dataset.csv",
    index=False
)

print("\nSaved Successfully")

print("dataset/final_dataset.csv")