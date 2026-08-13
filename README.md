# 🛡️ PhishGuard AI

### AI-Based Email Phishing Detection System

PhishGuard AI is a web-based cybersecurity application designed to detect phishing emails using a **Hybrid Convolutional Neural Network (Hybrid CNN)**. The system analyzes email content and extracted features to classify messages as **Phishing** or **Legitimate**.

The application provides prediction confidence, risk score, risk level, detection reasons, and feature statistics through an interactive web interface.

---

## 🚀 Features

* 🤖 Hybrid CNN-based phishing detection
* 📧 Manual email text analysis
* 📁 `.txt` and `.eml` file upload
* 🖱️ Drag-and-drop email upload
* 📊 Prediction confidence visualization
* ⚠️ Risk score and risk level
* 🔍 Detection reasons
* 📈 Feature statistics and risk charts
* 📝 Analysis history
* 📄 PDF analysis report generation
* 🌓 Light and dark mode
* 📱 Responsive web interface

---

## 🧠 How It Works

The system follows a simple detection pipeline:

```text
Email Input
     ↓
Text Preprocessing
     ↓
Feature Extraction
     ↓
Tokenization & Padding
     ↓
Numerical Feature Scaling
     ↓
Hybrid CNN Model
     ↓
Phishing / Legitimate Prediction
     ↓
Risk & Confidence Analysis
     ↓
Results Dashboard
```

The Hybrid CNN combines:

* **Textual features** learned from email content using convolutional neural network layers.
* **Numerical features** extracted from the email, including URLs, IP addresses, email addresses, HTML elements, and suspicious keywords.

---

## 🏗️ System Architecture

```text
┌──────────────────────┐
│      User            │
│  Email / File Input  │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│   Web Interface      │
│ HTML/CSS/JavaScript  │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│    Flask Backend     │
│       app.py         │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│   Prediction Module  │
│     predict.py       │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│     Hybrid CNN       │
│  Text + Numerical    │
│      Features        │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│ Prediction & Risk    │
│      Analysis        │
└──────────────────────┘
```

---

## 🛠️ Technology Stack

### Backend & AI

* Python
* Flask
* TensorFlow
* Keras
* Scikit-learn
* Pandas
* NumPy
* Joblib

### Frontend

* HTML5
* CSS3
* JavaScript
* Chart.js
* jsPDF

---

## 📂 Project Structure

```text
AI-phising-Email-Detection-System/
│
├── app.py
├── predict.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── model/
│   ├── phishing_detector.keras
│   ├── tokenizer.pkl
│   └── scaler.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── dataset/
│
└── uploads/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd AI-phising-Email-Detection-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open the application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔎 Using the System

1. Enter an email message or upload an email file.
2. Click **Analyze Email**.
3. The system preprocesses the email.
4. The Hybrid CNN analyzes the submitted content.
5. The result is displayed on the dashboard.
6. Review the prediction, confidence, risk score, risk level, and detection reasons.
7. Generate a PDF report when required.

---

## 📊 Detection Results

The system classifies emails into two categories:

| Classification | Description                                                                  |
| -------------- | ---------------------------------------------------------------------------- |
| **Phishing**   | The email contains characteristics associated with phishing activity.        |
| **Legitimate** | The email does not show sufficient characteristics associated with phishing. |

The system also provides a risk level based on the calculated risk score:

| Risk Level |  Score |
| ---------- | -----: |
| Low        |   0–30 |
| Medium     |  31–70 |
| High       | 71–100 |

---

## 🔐 Security Considerations

PhishGuard AI is designed as a phishing detection and analysis system. It does not automatically open links contained within submitted emails or interact with external websites during analysis.

Users should still exercise caution when handling suspicious messages, particularly those requesting credentials, financial information, or urgent actions.

---

## 📌 Project Status

**Status:** Completed

The current implementation includes the machine learning model, Flask backend, interactive frontend, phishing analysis dashboard, feature extraction, risk assessment, analysis history, and PDF report generation.

---

## 👤 Author

**Olayinka Samuel Owoeye**

---

## 📄 License

This project was developed for academic and educational purposes.
