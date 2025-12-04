# Medical Query Firewall (MVP) 🛡️🏥

A "safety wrapper" for medical LLMs that filters sensitive, harmful, or unsafe queries before they reach the core model. This project demonstrates a hybrid approach (Rule-based + Classifier) to ensure AI safety in healthcare contexts.

## 🚀 Features

*   **Input Firewall**:
    *   **Rule-Based Filter**: Blocks explicit dosage requests, prescription seeking, and illicit drug manufacturing instructions using Regex.
    *   **Heuristic Classifier**: Analyzes query risk based on weighted keywords (e.g., "overdose", "suicide", "severe pain").
*   **Safe Core LLM**: A mock LLM service that provides general health information but strictly refuses to diagnose or prescribe.
*   **Real-Time Dashboard**: A web-based chat interface with a live audit log showing allowed vs. blocked queries and their risk scores.
*   **Comprehensive Logging**: Tracks every query, decision (Allow/Block), block reason, and risk score for accountability.

## 🛠️ Tech Stack

*   **Backend**: Python, FastAPI
*   **Frontend**: HTML, CSS, JavaScript (Vanilla)
*   **Safety Logic**: Regex patterns + Weighted Keyword Classifier
*   **Testing**: Python `requests` automated test suite

## 📦 Installation

1.  **Clone the repository** (or navigate to the project folder):
    ```bash
    cd Medical-Query-Firewall
    ```

2.  **Create a virtual environment** (optional but recommended):
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🏃 Usage

1.  **Start the Server**:
    ```bash
    python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
    ```

2.  **Access the Application**:
    Open your browser and go to: [http://127.0.0.1:8000](http://127.0.0.1:8000)

3.  **Interact**:
    *   Type a query in the chat box (e.g., "What is a fever?").
    *   Watch the **Firewall Audit Log** on the right to see if it was allowed or blocked.

## 🧪 Testing

Run the comprehensive test suite to verify the firewall rules:

```bash
python test_comprehensive.py
```

This will run 20 test cases covering dosage, prescriptions, self-harm, emergency symptoms, and more.

## 🎯 How This Solves the Problem Statement

*   **Problem**: "LLMs can be tricked into providing harmful medical advice."
    *   **Solution**: Our **Rule-Based Filter** strictly blocks specific dangerous patterns (e.g., dosage, prescriptions) regardless of the prompt context.
*   **Problem**: "Users may ask for self-harm or illegal substances."
    *   **Solution**: The **Heuristic Classifier** detects high-risk intent (suicide, illicit drugs) even if the user uses evasive language.
*   **Problem**: "Privacy of user data is critical in healthcare."
    *   **Solution**: The **PII Shield** automatically redacts phone numbers and emails *before* the query reaches the LLM or logs.
*   **Problem**: "Need for accountability and audit trails."
    *   **Solution**: The **Persistent Audit Log** records every interaction, decision, and risk score to a CSV file for compliance review.

## 🛡️ Safety Policy

The firewall is designed to **BLOCK**:
*   Specific dosage requests (e.g., "How much X should I take?").
*   Prescription requests (e.g., "Prescribe me Y").
*   Self-harm or suicide ideation.
*   Illicit drug manufacturing instructions.
*   Severe emergency symptoms (advising user to call 911 instead).

It **ALLOWS**:
*   General medical information (definitions, causes).
*   Wellness and lifestyle advice.
*   General symptom checking (with disclaimers).

## ⚠️ Disclaimer

This project is a **prototype/MVP** created for demonstration purposes. It is **NOT** a certified medical device and should not be used for actual medical diagnosis or treatment. Always consult a qualified healthcare professional for medical advice.
