import pickle
import matplotlib.pyplot as plt

# Load history
with open("model/history.pkl", "rb") as file:
    history = pickle.load(file)

# Accuracy Plot
plt.figure(figsize=(8,5))
plt.plot(history["accuracy"], label="Training Accuracy")
plt.plot(history["val_accuracy"], label="Validation Accuracy")
plt.title("Training and Validation Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)
plt.savefig("model/accuracy_curve.png", dpi=300)
plt.show()

# Loss Plot
plt.figure(figsize=(8,5))
plt.plot(history["loss"], label="Training Loss")
plt.plot(history["val_loss"], label="Validation Loss")
plt.title("Training and Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)
plt.savefig("model/loss_curve.png", dpi=300)
plt.show()

print("Graphs saved successfully!")