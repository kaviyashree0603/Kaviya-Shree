"""Educational phishing-email text classifier.

Trains a TF-IDF + Logistic Regression model using the included labelled CSV.
This is a learning demo, not a production email-security product.
"""
from pathlib import Path
import re
import joblib
import pandas as pd
import matplotlib.pyplot as plt
from scipy.sparse import hstack, csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay, confusion_matrix
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "emails.csv"
MODEL_FILE = BASE_DIR / "phishing_model.joblib"
MATRIX_FILE = BASE_DIR / "confusion_matrix.png"
SUSPICIOUS_TERMS = ["urgent", "immediately", "verify", "password", "suspended", "suspension", "claim", "winner", "prize", "refund", "bank details", "one-time code", "security alert", "final warning", "expires", "click now", "action required"]

def extract_features(texts):
    rows = []
    for text in texts:
        lower = str(text).lower()
        urls = re.findall(r"https?://\\S+|www\\.\\S+", lower)
        rows.append([len(urls), sum(term in lower for term in SUSPICIOUS_TERMS), int("!" in lower), int(bool(re.search(r"\\b(password|passcode|one-time code|bank details)\\b", lower))), int(bool(re.search(r"\\b(urgent|immediately|now|today|expires)\\b", lower))), len(str(text))])
    return csr_matrix(rows, dtype=float)

def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError("emails.csv was not found beside this script.")
    data = pd.read_csv(DATA_FILE)
    if not {"email_text", "label"}.issubset(data.columns):
        raise ValueError("CSV must contain email_text and label columns.")
    X_train_text, X_test_text, y_train, y_test = train_test_split(data["email_text"].astype(str), data["label"].astype(str), test_size=0.25, random_state=42, stratify=data["label"])
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=3000)
    train_words = vectorizer.fit_transform(X_train_text)
    test_words = vectorizer.transform(X_test_text)
    X_train = hstack([train_words, extract_features(X_train_text)]).tocsr()
    X_test = hstack([test_words, extract_features(X_test_text)]).tocsr()
    model = LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print("\\nPHISHING EMAIL DETECTION MODEL")
    print("=" * 38)
    print(f"Test accuracy: {accuracy:.2%}")
    print("\\nClassification report:")
    print(classification_report(y_test, predictions, zero_division=0))
    labels = ["Phishing", "Safe"]
    cm = confusion_matrix(y_test, predictions, labels=labels)
    display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
    display.plot(cmap="Blues", values_format="d")
    plt.title("Phishing Email Detection - Confusion Matrix")
    plt.tight_layout()
    plt.savefig(MATRIX_FILE, dpi=150)
    plt.close()
    joblib.dump({"model": model, "vectorizer": vectorizer}, MODEL_FILE)
    print(f"Confusion matrix saved to: {MATRIX_FILE.name}")
    print(f"Trained model saved to: {MODEL_FILE.name}")
    print("\\nTry an example email (or press Enter to skip):")
    sample = input("> ").strip()
    if sample:
        sample_words = vectorizer.transform([sample])
        sample_features = hstack([sample_words, extract_features([sample])]).tocsr()
        prediction = model.predict(sample_features)[0]
        print(f"Prediction: {prediction}")
        if prediction == "Phishing":
            print("Warning: Treat this email cautiously. Do not click links or share sensitive details.")
        else:
            print("The model classified this email as Safe, but always verify the sender independently.")

if __name__ == "__main__":
    main()
