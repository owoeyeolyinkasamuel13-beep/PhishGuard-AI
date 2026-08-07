import pandas as pd

df = pd.read_csv("dataset/engineered_dataset.csv")

# Show the row with the highest risk score
row = df.loc[df["risk_score"].idxmax()]

print("=" * 60)
print("EMAIL WITH HIGHEST RISK SCORE")
print("=" * 60)

print("Risk Score:", row["risk_score"])
print("URL Count:", row["url_count"])
print("Suspicious Keywords:", row["suspicious_keyword_count"])
print("Uppercase Words:", row["uppercase_word_count"])
print("Exclamation Marks:", row["exclamation_count"])

print("\nSender:")
print(row["sender"])

print("\nSubject:")
print(row["subject"])

print("\nBody:")
print(row["body"][:1000])  # Show the first 1000 characters