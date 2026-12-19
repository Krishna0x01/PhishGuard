
import joblib
from feature_extraction import extract_features

# Load trained model
saved = joblib.load("models/phishing_url_model.pkl")

model = saved["model"]
features = saved["features"]

def check_url(url):

    X = extract_features(url)[features]

    prediction = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]

    phishing_index = list(model.classes_).index(1)
    risk = probabilities[phishing_index] * 100

    if prediction == 1:
        result = "PHISHING"
    else:
        result = "LEGITIMATE"

    print("\nURL:", url)
    print("Prediction:", result)
    print(f"Phishing model score: {risk:.2f}%")

    return result

# Test URLs
check_url("https://www.google.com")
check_url("http://secure-login-verify-account.example.com")
