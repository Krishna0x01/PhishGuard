
import joblib

model = joblib.load(
    "models/phishing_email_model.pkl"
)

def detect_email(email):

    prediction = model.predict([email])[0]
    probabilities = model.predict_proba([email])[0]

    spam_index = list(model.classes_).index(1)
    score = probabilities[spam_index] * 100

    if prediction == 1:
        result = "SPAM"
    else:
        result = "LEGITIMATE"

    print("\nEmail:", email)
    print("Prediction:", result)
    print(f"Spam model score: {score:.2f}%")

# Test examples
detect_email(
    "Congratulations! You won a free prize. "
    "Click here to claim your reward immediately."
)

detect_email(
    "Hello, please find the meeting report "
    "attached. Thank you."
)
