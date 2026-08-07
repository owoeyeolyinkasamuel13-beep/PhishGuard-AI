import numpy as np
import matplotlib.pyplot as plt

from tensorflow.keras.models import load_model

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# =====================================
# Load Trained Model
# =====================================

model = load_model("model/phishing_detector.keras")

print("=" * 60)
print("MODEL LOADED SUCCESSFULLY")
print("=" * 60)


# =====================================
# Load Test Data
# =====================================

X_text_test = np.load("model/X_text_test.npy")
X_feat_test = np.load("model/X_feat_test.npy")
y_test = np.load("model/y_test.npy")

print("Test Data Loaded.")


# =====================================
# Predict
# =====================================

probabilities = model.predict(
    [X_text_test, X_feat_test]
)

predictions = (probabilities > 0.5).astype(int).flatten()


# =====================================
# Evaluation Metrics
# =====================================

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions)
recall = recall_score(y_test, predictions)
f1 = f1_score(y_test, predictions)

print("=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1-Score : {f1:.4f}")


# =====================================
# Classification Report
# =====================================

print("=" * 60)
print("CLASSIFICATION REPORT")
print("=" * 60)

print(
    classification_report(
        y_test,
        predictions,
        target_names=[
            "Legitimate",
            "Phishing"
        ]
    )
)


# =====================================
# Confusion Matrix
# =====================================

cm = confusion_matrix(
    y_test,
    predictions
)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=[
        "Legitimate",
        "Phishing"
    ]
)

disp.plot(cmap="Blues")

plt.title("Confusion Matrix")

plt.savefig(
    "model/confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()