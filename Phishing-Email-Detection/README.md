# Phishing Email Detection Model

A beginner-friendly machine-learning mini project that classifies email text as **Phishing** or **Safe** using Scikit-learn.

## Features
- Labelled example dataset (emails.csv)
- TF-IDF text features (unigrams and bigrams)
- Additional indicators: URL count, suspicious terms, urgency language, credential requests, exclamation marks, and message length
- Logistic Regression classifier
- Accuracy and classification report
- Confusion matrix saved as confusion_matrix.png
- Trained model saved as phishing_model.joblib
- Optional interactive email example after training

## Setup
Use Python 3.9 or later. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run:

```bash
python phishing_detector.py
```

## Dataset
emails.csv contains short, synthetic educational examples labelled Phishing or Safe. URLs use the reserved .invalid domain and are not real destinations.

## Important limitations
This is a classroom demonstration, not a production-grade email security system. Accuracy on this small synthetic dataset does not represent real-world performance. A larger, diverse, responsibly sourced dataset is needed for meaningful evaluation. The model does not verify sender identity, inspect attachments, resolve URLs, or prove whether a message is genuine. A Safe prediction is not a guarantee; verify unexpected messages independently.

## Learning outcomes
Text preprocessing, TF-IDF, feature engineering, train/test split, Logistic Regression, and model evaluation using accuracy and a confusion matrix.
