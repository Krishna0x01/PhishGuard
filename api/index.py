
from flask import Flask, render_template, request
import joblib
import os
import sys

# Get project directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API_DIR = os.path.dirname(os.path.abspath(__file__))

# Import feature extraction from project root
sys.path.insert(0, BASE_DIR)

from feature_extraction import extract_features

# Configure Flask paths
app = Flask(
    __name__,
    template_folder=os.path.join(API_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
    static_url_path="/static"
)

# Load URL model
url_model_path = os.path.join(
    API_DIR, "models", "phishing_url_model.pkl"
)

url_saved = joblib.load(url_model_path)

url_model = url_saved["model"]
url_features = url_saved["features"]

# Load Email model
email_model_path = os.path.join(
    API_DIR, "models", "phishing_email_model.pkl"
)

email_model = joblib.load(email_model_path)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    score = None
    input_value = ""
    scan_type = "url"
    error = None

    if request.method == "POST":

        scan_type = request.form.get("scan_type", "url")
        input_value = request.form.get("content", "").strip()

        try:

            if not input_value:
                raise ValueError("Please enter some content.")

            # URL DETECTION
            if scan_type == "url":

                if not input_value.startswith(("http://", "https://")):
                    input_value = "https://" + input_value

                features = extract_features(input_value)
                features = features[url_features]

                prediction = url_model.predict(features)[0]
                probabilities = url_model.predict_proba(features)[0]

                phishing_index = list(url_model.classes_).index(1)

                score = float(probabilities[phishing_index] * 100)

                if prediction == 1:
                    result = "PHISHING"
                elif score >= 40:
                    result = "SUSPICIOUS"
                else:
                    result = "LEGITIMATE"

            # EMAIL DETECTION
            elif scan_type == "email":

                prediction = email_model.predict([input_value])[0]

                probabilities = email_model.predict_proba(
                    [input_value]
                )[0]

                spam_index = list(email_model.classes_).index(1)

                score = float(probabilities[spam_index] * 100)

                result = (
                    "SPAM" if prediction == 1 else "LEGITIMATE"
                )

            else:
                raise ValueError("Invalid scan type.")

        except Exception as e:
            error = str(e)
            print("Error:", error)

    return render_template(
        "index.html",
        result=result,
        score=score,
        input_value=input_value,
        scan_type=scan_type,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
