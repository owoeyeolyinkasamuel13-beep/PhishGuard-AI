import pandas as pd

df = pd.read_csv("dataset/engineered_dataset.csv")

# Legitimate emails
legitimate = df[df["label"] == 0].sample(100, random_state=42)

# Phishing emails
phishing = df[df["label"] == 1].sample(10, random_state=42)

legitimate.to_csv(
    "test_samples/legitimate_samples.csv",
    index=False
)

phishing.to_csv(
    "test_samples/phishing_samples.csv",
    index=False
)

print("Test samples exported successfully.")