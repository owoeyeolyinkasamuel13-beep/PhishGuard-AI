import re
import joblib
import nltk
import numpy as np
import pandas as pd

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences


df = pd.read_csv("dataset/engineered_dataset.csv")

stop_words = set(stopwords.words("english"))

lemmatizer = WordNetLemmatizer()

def preprocess_text(text):

    text = str(text).lower()

    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)

    # Remove email addresses
    text = re.sub(r'[\w\.-]+@[\w\.-]+', ' ', text)

    # Remove numbers
    text = re.sub(r'\d+', ' ', text)

    # Remove punctuation
    text = re.sub(r'[^a-z\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    words = []

    for word in text.split():

        if word not in stop_words:

            words.append(
                lemmatizer.lemmatize(word)
            )

    return " ".join(words)
df["clean_text"] = df["email_text"].apply(preprocess_text)

print("=" * 60)
print("TEXT PREPROCESSING COMPLETED")
print("=" * 60)

print(df[["email_text", "clean_text"]].head())

# =====================================
# Tokenization
# =====================================

MAX_WORDS = 10000
MAX_SEQUENCE_LENGTH = 300

tokenizer = Tokenizer(
    num_words=MAX_WORDS,
    oov_token="<OOV>"
)

tokenizer.fit_on_texts(df["clean_text"])

sequences = tokenizer.texts_to_sequences(df["clean_text"])

X_text = pad_sequences(
    sequences,
    maxlen=MAX_SEQUENCE_LENGTH,
    padding="post",
    truncating="post"
)

print("=" * 60)
print("TOKENIZATION COMPLETED")
print("=" * 60)
print("Shape:", X_text.shape)

# =====================================
# Numerical Features
# =====================================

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

X_features = df[feature_columns]

scaler = StandardScaler()

X_features = scaler.fit_transform(X_features)

print("=" * 60)
print("NUMERICAL FEATURES READY")
print("=" * 60)
print(X_features.shape)

# =====================================
# Label Encoding
# =====================================

label_encoder = LabelEncoder()

y = label_encoder.fit_transform(df["label"])

print("=" * 60)
print("LABEL ENCODING COMPLETED")
print("=" * 60)
print("Classes:", label_encoder.classes_)



# =====================================
# Train / Validation / Test Split
# =====================================

X_text_train, X_text_temp, X_feat_train, X_feat_temp, y_train, y_temp = train_test_split(
    X_text,
    X_features,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

X_text_val, X_text_test, X_feat_val, X_feat_test, y_val, y_test = train_test_split(
    X_text_temp,
    X_feat_temp,
    y_temp,
    test_size=0.50,
    random_state=42,
    stratify=y_temp
)

print("=" * 60)
print("DATA SPLIT COMPLETED")
print("=" * 60)

print("Training:", X_text_train.shape)
print("Validation:", X_text_val.shape)
print("Testing:", X_text_test.shape)



# =====================================
# Save Objects
# =====================================

joblib.dump(tokenizer, "model/tokenizer.pkl")
joblib.dump(scaler, "model/scaler.pkl")
joblib.dump(label_encoder, "model/label_encoder.pkl")

print("=" * 60)
print("PREPROCESSING OBJECTS SAVED")
print("=" * 60)


# =====================================
# Save Processed Data
# =====================================

np.save("model/X_text_train.npy", X_text_train)
np.save("model/X_text_val.npy", X_text_val)
np.save("model/X_text_test.npy", X_text_test)

np.save("model/X_feat_train.npy", X_feat_train)
np.save("model/X_feat_val.npy", X_feat_val)
np.save("model/X_feat_test.npy", X_feat_test)

np.save("model/y_train.npy", y_train)
np.save("model/y_val.npy", y_val)
np.save("model/y_test.npy", y_test)

print("=" * 60)
print("PROCESSED DATA SAVED")
print("=" * 60)
