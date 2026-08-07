import pandas as pd
import re

# Load the master dataset
df = pd.read_csv("dataset/master_dataset.csv")


# ---------------------------------------
# Email Cleaning Function
# ---------------------------------------

def clean_email(text):

    if pd.isna(text):
        return ""

    text = str(text)

    # Remove HTML tags
    text = re.sub(r'<[^>]+>', ' ', text)

    # Remove email routing headers
    headers = [
        "Return-Path:",
        "Received:",
        "Authentication-Results:",
        "Delivered-To:",
        "X-Originating-IP:",
        "X-Mailer:",
        "MIME-Version:",
        "Content-Type:",
        "Content-Transfer-Encoding:",
        "Message-ID:",
        "DKIM-Signature:",
        "Received-SPF:",
        "X-Spam-Status:",
        "X-Spam-Score:",
        "X-Spam-Level:"
    ]

    for header in headers:
        text = re.sub(header + r".*", " ", text, flags=re.IGNORECASE)

    # Remove URLs
    text = re.sub(r'https?://\S+', ' ', text)
    text = re.sub(r'www\.\S+', ' ', text)

    # Remove email addresses
    text = re.sub(r'[\w\.-]+@[\w\.-]+', ' ', text)

    # Remove IP addresses
    text = re.sub(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', ' ', text)

    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


# Clean subject and body
df["subject"] = df["subject"].apply(clean_email)
df["body"] = df["body"].apply(clean_email)

# Combine them again
df["email_text"] = df["subject"] + " " + df["body"]

# Save cleaned dataset
df.to_csv(
    "dataset/cleaned_dataset.csv",
    index=False
)

print("="*60)
print("EMAIL CLEANING COMPLETED")
print("="*60)

print(df[["subject", "body"]].head())

print("\nDataset Shape:")
print(df.shape)