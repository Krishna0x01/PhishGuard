
import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

print("Loading email dataset...")

df = pd.read_csv("dataset/phishing_emails.csv")

# Remove missing and duplicate emails
df = df.dropna(subset=["text_combined", "label"])
df = df.drop_duplicates(subset=["text_combined"])

X = df["text_combined"].astype(str)

# Original labels: 0 = legitimate, 1 = spam
y = df["label"].astype(int)

print("Dataset size:", len(df))
print("Preparing training and testing data...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create TF-IDF + Logistic Regression pipeline
model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            max_features=30000,
            ngram_range=(1, 2),
            stop_words="english",
            min_df=2,
            sublinear_tf=True
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )
    )
])

print("Training email model...")

model.fit(X_train, y_train)

print("\nEvaluating model...")

predictions = model.predict(X_test)

print("\nAccuracy:",
      accuracy_score(y_test, predictions))

print("\nClassification Report:")

print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Spam"]
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
os.makedirs("models", exist_ok=True)

joblib.dump(
    model,
    "models/phishing_email_model.pkl"
)

print("\nEmail model saved successfully!")
