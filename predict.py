import re
import joblib
import numpy as np
import pandas as pd

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


# =====================================
# Load AI Components
# =====================================

model = load_model("model/phishing_detector.keras")

tokenizer = joblib.load("model/tokenizer.pkl")

scaler = joblib.load("model/scaler.pkl")


# Model Settings
MAX_SEQUENCE_LENGTH = 300

print("AI model loaded successfully.")

def preprocess_text(text):

    text = str(text).lower()

    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)

    text = re.sub(r'[\w\.-]+@[\w\.-]+', ' ', text)

    text = re.sub(r'\d+', ' ', text)

    text = re.sub(r'[^a-z\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text).strip()

    return text

def extract_features(email):

    email = str(email)

    features = {}

    # URL Features
    features["urls"] = len(
        re.findall(r'https?://\S+|www\.\S+', email)
    )

    # Metadata
    features["has_sender"] = 1
    features["has_receiver"] = 1
    features["has_urls"] = int(features["urls"] > 0)

    # Text Statistics
    features["word_count"] = len(email.split())
    features["character_count"] = len(email)

    features["uppercase_word_count"] = sum(
        word.isupper()
        for word in email.split()
    )

    features["exclamation_count"] = email.count("!")
    features["question_count"] = email.count("?")

    # Security Features
    features["url_count"] = features["urls"]

    features["email_address_count"] = len(
        re.findall(r'[\w\.-]+@[\w\.-]+', email)
    )

    features["ip_address_count"] = len(
        re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', email)
    )

    features["html_tag_count"] = len(
        re.findall(r'<[^>]+>', email)
    )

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

    keyword_count = 0

    text = email.lower()

    for word in keywords:
        keyword_count += text.count(word)

    features["suspicious_keyword_count"] = keyword_count

    # Risk Score
    features["risk_score"] = (
        min(features["url_count"], 10) * 3
        + min(features["suspicious_keyword_count"], 20) * 2
        + min(features["exclamation_count"], 20)
        + min(features["uppercase_word_count"], 30)
    )

    return features

# =====================================
# Prediction Function
# =====================================

def predict_email(email_text):

    # Clean the email
    clean_text = preprocess_text(email_text)

    # Convert text to sequence
    sequence = tokenizer.texts_to_sequences([clean_text])

    # Pad sequence
    X_text = pad_sequences(
        sequence,
        maxlen=MAX_SEQUENCE_LENGTH,
        padding="post",
        truncating="post"
    )

    # Extract numerical features
    features = extract_features(email_text)

    feature_vector = np.array([[
        features["urls"],
        features["has_sender"],
        features["has_receiver"],
        features["has_urls"],
        features["word_count"],
        features["character_count"],
        features["uppercase_word_count"],
        features["exclamation_count"],
        features["question_count"],
        features["url_count"],
        features["email_address_count"],
        features["ip_address_count"],
        features["html_tag_count"],
        features["suspicious_keyword_count"],
        features["risk_score"]
    ]])


    detection_reasons = []

    if features["url_count"] > 0:
        detection_reasons.append(f"{features['url_count']} URL(s) detected")

    if features["email_address_count"] > 0:
        detection_reasons.append(f"{features['email_address_count']} email address(es) detected")

    if features["ip_address_count"] > 0:
        detection_reasons.append("IP address detected")

    if features["html_tag_count"] > 0:
        detection_reasons.append("HTML content detected")

    if features["suspicious_keyword_count"] > 0:
        detection_reasons.append(
            f"{features['suspicious_keyword_count']} suspicious keyword(s) found"
        )
           
    if features["risk_score"] >= 50:
        detection_reasons.append("High calculated risk score")

 
    # Scale numerical features
    feature_columns = [
    "urls",
    "has_sender",
    "has_receiver",
    "has_urls",
    "word_count",
    "character_count",
    "uppercase_word_count",
    "exclamation_count",
    "question_count",
    "url_count",
    "email_address_count",
    "ip_address_count",
    "html_tag_count",
    "suspicious_keyword_count",
    "risk_score"
    ]

    feature_df = pd.DataFrame(
    feature_vector,
    columns=feature_columns
)

    X_features = scaler.transform(feature_df)

    # Make prediction
    probability = model.predict(
        [X_text, X_features],
        verbose=0
    )[0][0]

    prediction = "Phishing" if probability >= 0.5 else "Legitimate"

    confidence = float(
    probability if prediction == "Phishing"
    else (1 - probability)
    )

    # Risk Level
    if confidence >= 80:
        risk_level = "High"
    elif confidence >= 50:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {

        "prediction": prediction,

        "confidence": round(confidence * 100,2),

        "risk_score": features["risk_score"],

        "risk_level": risk_level,

        "reasons": detection_reasons,

        "url_count": features["url_count"],
        "suspicious_keyword_count": features["suspicious_keyword_count"],
        "email_address_count": features["email_address_count"],
        "ip_address_count": features["ip_address_count"],
        "html_tag_count": features["html_tag_count"]

    }

if __name__ == "__main__":

    sample_email = """
    Dear Customer,

    Your account has been suspended.

    Please click the link below immediately to verify your login credentials.

    https://secure-bank-login.com

    Thank you.
    """

    result = predict_email(sample_email)

    print(result)