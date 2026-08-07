import numpy as np
import tensorflow as tf
import pickle

from tensorflow.keras.models import Model
from tensorflow.keras.layers import (
    Input,
    Embedding,
    Conv1D,
    MaxPooling1D,
    GlobalMaxPooling1D,
    Dense,
    Dropout,
    Concatenate,
    BatchNormalization
)

from tensorflow.keras.callbacks import (
    EarlyStopping,
    ModelCheckpoint
)

# =====================================
# Load Processed Data
# =====================================

X_text_train = np.load("model/X_text_train.npy")
X_text_val = np.load("model/X_text_val.npy")
X_text_test = np.load("model/X_text_test.npy")

X_feat_train = np.load("model/X_feat_train.npy")
X_feat_val = np.load("model/X_feat_val.npy")
X_feat_test = np.load("model/X_feat_test.npy")

y_train = np.load("model/y_train.npy")
y_val = np.load("model/y_val.npy")
y_test = np.load("model/y_test.npy")

print("=" * 60)
print("DATA LOADED SUCCESSFULLY")
print("=" * 60)

print("Training Text:", X_text_train.shape)
print("Training Features:", X_feat_train.shape)
print("Training Labels:", y_train.shape)


# =====================================
# Hyperparameters
# =====================================

VOCAB_SIZE = 10000
MAX_SEQUENCE_LENGTH = 300
EMBEDDING_DIM = 128
NUM_FEATURES = 15


# =====================================
# Text Input Branch
# =====================================

text_input = Input(
    shape=(MAX_SEQUENCE_LENGTH,),
    name="Text_Input"
)

text_branch = Embedding(
    input_dim=VOCAB_SIZE,
    output_dim=EMBEDDING_DIM
)(text_input)

text_branch = Conv1D(
    filters=128,
    kernel_size=5,
    activation="relu"
)(text_branch)

text_branch = MaxPooling1D(pool_size=2)(text_branch)

text_branch = Conv1D(
    filters=64,
    kernel_size=3,
    activation="relu"
)(text_branch)

text_branch = GlobalMaxPooling1D()(text_branch)

text_branch = Dropout(0.5)(text_branch)


# =====================================
# Security Feature Branch
# =====================================

feature_input = Input(
    shape=(NUM_FEATURES,),
    name="Feature_Input"
)

feature_branch = Dense(
    64,
    activation="relu"
)(feature_input)

feature_branch = BatchNormalization()(feature_branch)

feature_branch = Dropout(0.3)(feature_branch)

feature_branch = Dense(
    32,
    activation="relu"
)(feature_branch)

feature_branch = Dropout(0.2)(feature_branch)


# =====================================
# Feature Fusion
# =====================================

combined = Concatenate()(
    [text_branch, feature_branch]
)

combined = Dense(
    128,
    activation="relu"
)(combined)

combined = BatchNormalization()(combined)

combined = Dropout(0.5)(combined)

combined = Dense(
    64,
    activation="relu"
)(combined)

output = Dense(
    1,
    activation="sigmoid",
    name="Prediction"
)(combined)



# =====================================
# Build Model
# =====================================

model = Model(
    inputs=[text_input, feature_input],
    outputs=output
)

model.summary()


# =====================================
# Compile Model
# =====================================

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=[
        "accuracy"
    ]
)


# =====================================
# Training Callbacks
# =====================================

early_stopping = EarlyStopping(
    monitor="val_loss",
    patience=5,
    restore_best_weights=True
)

checkpoint = ModelCheckpoint(
    "model/phishing_detector.keras",
    monitor="val_accuracy",
    save_best_only=True,
    verbose=1
)



# =====================================
# Train Model
# =====================================

history = model.fit(
    x=[X_text_train, X_feat_train],
    y=y_train,

    validation_data=(
        [X_text_val, X_feat_val],
        y_val
    ),

    epochs=20,
    batch_size=32,

    callbacks=[
        early_stopping,
        checkpoint
    ],

    verbose=1
)


# =====================================
# Save Training History
# =====================================

with open("model/history.pkl", "wb") as file:
    pickle.dump(history.history, file)

print("=" * 60)
print("TRAINING HISTORY SAVED")
print("=" * 60)



# =====================================
# Evaluate Model
# =====================================

loss, accuracy = model.evaluate(
    [X_text_test, X_feat_test],
    y_test,
    verbose=0
)

print("=" * 60)
print("FINAL TEST RESULTS")
print("=" * 60)

print(f"Test Loss: {loss:.4f}")
print(f"Test Accuracy: {accuracy:.4f}")


# =====================================
# Save Final Model
# =====================================

model.save("model/final_phishing_detector.keras")

print("=" * 60)
print("MODEL SAVED SUCCESSFULLY")
print("=" * 60)


