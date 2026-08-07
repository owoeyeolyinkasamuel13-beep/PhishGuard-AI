import pandas as pd
import re

# Load master dataset
df = pd.read_csv("dataset/cleaned_dataset.csv")

# Combine subject and body
df["email_text"] = (
    df["subject"].fillna("") + " " +
    df["body"].fillna("")
)

# ----------------------------
# Sender Domain
# ----------------------------

def extract_domain(email):
    if pd.isna(email) or email == "Unknown":
        return "Unknown"

    match = re.search(r'@([\w.-]+)', str(email))
    if match:
        return match.group(1).lower()

    return "Unknown"

df["sender_domain"] = df["sender"].apply(extract_domain)
df["receiver_domain"] = df["receiver"].apply(extract_domain)

# ----------------------------
# Presence Features
# ----------------------------

df["has_sender"] = (df["sender"] != "Unknown").astype(int)
df["has_receiver"] = (df["receiver"] != "Unknown").astype(int)
df["has_urls"] = (df["urls"] > 0).astype(int)

# ----------------------------
# Text Statistics
# ----------------------------

df["word_count"] = df["email_text"].apply(
    lambda x: len(str(x).split())
)

df["character_count"] = df["email_text"].apply(
    lambda x: len(str(x))
)

df["uppercase_word_count"] = df["email_text"].apply(
    lambda x: sum(word.isupper() for word in str(x).split())
)

df["exclamation_count"] = df["email_text"].str.count("!")

df["question_count"] = df["email_text"].str.count(r"\?")

# ----------------------------
# URL Count
# ----------------------------

url_pattern = r'https?://\S+|www\.\S+'

df["url_count"] = df["email_text"].apply(
    lambda x: len(re.findall(url_pattern, str(x)))
)

# ----------------------------
# Email Address Count
# ----------------------------

email_pattern = r'[\w\.-]+@[\w\.-]+'

df["email_address_count"] = df["email_text"].apply(
    lambda x: len(re.findall(email_pattern, str(x)))
)

# ----------------------------
# IP Address Count
# ----------------------------

ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

df["ip_address_count"] = df["email_text"].apply(
    lambda x: len(re.findall(ip_pattern, str(x)))
)

# ----------------------------
# HTML Tags
# ----------------------------

html_pattern = r'<[^>]+>'

df["html_tag_count"] = df["email_text"].apply(
    lambda x: len(re.findall(html_pattern, str(x)))
)

# ----------------------------
# Suspicious Keywords
# ----------------------------

import re

keywords = [
    "verify",
    "account",
    "login",
    "password",
    "bank",
    "urgent",
    "click",
    "update",
    "confirm",
    "payment",
    "invoice",
    "security",
    "limited",
    "winner",
    "gift",
    "free",
    "bonus",
    "bitcoin",
    "crypto",
    "refund"
]

def keyword_count(text):

    text = str(text).lower()

    count = 0

    for word in keywords:

        count += len(
            re.findall(
                rf"\b{re.escape(word)}\b",
                text
            )
        )

    return count

df["suspicious_keyword_count"] = df["email_text"].apply(keyword_count)

# ----------------------------
# Risk Score
# ----------------------------

df["risk_score"] = (
    df["url_count"].clip(upper=10) * 3
    + df["suspicious_keyword_count"].clip(upper=20) * 25
    + df["exclamation_count"].clip(upper=20)
    + df["uppercase_word_count"].clip(upper=30)
)

# Save
df.to_csv(
    "dataset/engineered_dataset.csv",
    index=False
)

print("="*60)
print("FEATURE ENGINEERING COMPLETED")
print("="*60)

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())