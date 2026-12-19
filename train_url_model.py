
import pandas as pd
import joblib

from sklearn.model_selection import GroupShuffleSplit
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from feature_extraction import extract_features, FEATURES

print("Loading dataset...")

df = pd.read_csv("dataset/phishing_urls.csv")

# Remove invalid records
df = df.dropna(subset=["URL", "Domain", "label"])

# Extract the same features for every URL
print("Extracting URL features...")

X = pd.DataFrame(
    [extract_features(url).iloc[0].to_dict()
     for url in df["URL"]],
    columns=FEATURES
)

# Original: 1 = legitimate, 0 = phishing
# Model:    1 = phishing, 0 = legitimate
y = 1 - df["label"].astype(int)

# Split by domain to reduce data leakage
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=df["Domain"])
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

print("Training Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=20,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

print("\nMODEL EVALUATION")

print("Accuracy:",
      accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Phishing"]
))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Save trained model
joblib.dump(
    {
        "model": model,
        "features": FEATURES
    },
    "models/phishing_url_model.pkl"
)

print("\nModel saved successfully!")
