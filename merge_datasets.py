import pandas as pd
import numpy as np

# ==========================
# Load the datasets
# ==========================

enron = pd.read_csv("dataset/Enron.csv")
ling = pd.read_csv("dataset/Ling.csv")
nazario = pd.read_csv("dataset/Nazario.csv")

# ==========================
# Standardize Enron
# ==========================

enron["sender"] = np.nan
enron["receiver"] = np.nan
enron["date"] = np.nan
enron["urls"] = 0
enron["dataset"] = "Enron"

# ==========================
# Standardize Ling
# ==========================

ling["sender"] = np.nan
ling["receiver"] = np.nan
ling["date"] = np.nan
ling["urls"] = 0
ling["dataset"] = "Ling"

# ==========================
# Standardize Nazario
# ==========================

nazario["dataset"] = "Nazario"

# ==========================
# Keep the same columns
# ==========================

columns = [
    "sender",
    "receiver",
    "date",
    "subject",
    "body",
    "urls",
    "label",
    "dataset"
]

enron = enron[columns]
ling = ling[columns]
nazario = nazario[columns]

# ==========================
# Merge all datasets
# ==========================

merged = pd.concat(
    [enron, ling, nazario],
    ignore_index=True
)

# ==========================
# Fill missing values
# ==========================

merged["sender"] = merged["sender"].fillna("Unknown")
merged["receiver"] = merged["receiver"].fillna("Unknown")
merged["date"] = merged["date"].fillna("Unknown")
merged["subject"] = merged["subject"].fillna("")
merged["body"] = merged["body"].fillna("")
merged["urls"] = merged["urls"].fillna(0)

# ==========================
# Remove duplicate emails
# ==========================

merged.drop_duplicates(inplace=True)

# ==========================
# Combine subject and body
# ==========================

merged["email_text"] = (
    merged["subject"] + " " + merged["body"]
)

# ==========================
# Save
# ==========================

merged.to_csv(
    "dataset/master_dataset.csv",
    index=False
)

print("="*50)
print("MASTER DATASET CREATED SUCCESSFULLY")
print("="*50)

print("\nShape:")
print(merged.shape)

print("\nColumns:")
print(merged.columns.tolist())

print("\nDataset Distribution:")
print(merged["dataset"].value_counts())

print("\nLabel Distribution:")
print(merged["label"].value_counts())