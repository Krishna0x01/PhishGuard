# 🛡️ PhishGuard – Phishing Detection System

**PhishGuard** is a machine-learning-based cybersecurity web application designed to detect phishing URLs and suspicious email messages. It uses trained machine-learning models to analyze user-provided URLs and email content and identify potential security threats.

🌐 **Live Demo:** https://phishprotect-xi.vercel.app/

📂 **GitHub Repository:** https://github.com/Krishna0x01/PhishGuard

## 🚀 Features

- **Phishing URL Detection:** Analyzes URLs to identify potentially malicious websites.
- **Email Spam Detection:** Classifies email messages as SPAM or LEGITIMATE.
- **Machine Learning Integration:** Uses trained machine-learning models for predictions.
- **URL Feature Extraction:** Extracts relevant URL characteristics for phishing detection.
- **Prediction Score:** Displays the phishing probability score.
- **Web-Based Interface:** Provides a simple and user-friendly interface.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Web Framework:** Flask
- **Machine Learning:** Scikit-learn
- **Data Processing:** NumPy and Pandas
- **Model Serialization:** Joblib
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Vercel
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
PhishGuard/
│
├── api/
│   ├── index.py
│   │
│   ├── models/
│   │   ├── phishing_email_model.pkl
│   │   └── phishing_url_model.pkl
│   │
│   └── templates/
│       └── index.html
│
├── static/
│   └── logo.png
│
├── check_mails.py
├── check_urls.py
├── feature_extraction.py
├── test.py
├── test_email.py
├── train_email_model.py
├── train_url_model.py
│
├── requirements.txt
├── vercel.json
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Krishna0x01/PhishGuard.git
```

### 2. Navigate to the project directory

```bash
cd PhishGuard
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python api/index.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

*Note: The local run command assumes api/index.py includes a Flask development-server entry point.*

## 🔍 How It Works

### 1. Phishing URL Detection

1. The user enters a website URL.
2. The application extracts relevant URL features.
3. Extracted features are passed to the trained URL detection model.
4. The model predicts whether the URL is phishing or legitimate.
5. The application displays the classification result and phishing probability score.

### 2. Email Spam Detection

1. The user enters an email message.
2. The email content is passed to the trained email classification model.
3. The model analyzes the message.
4. The application predicts whether the email is spam or legitimate.
5. The result and prediction score are displayed.

## 🎯 Project Objective

The primary objective of PhishGuard is to demonstrate the application of machine learning in cybersecurity.

It aims to help users identify potentially malicious URLs and suspicious email messages through an easy-to-use web application.

## 🔮 Future Enhancements

- Integration with real-time threat intelligence APIs.
- Improved phishing detection accuracy.
- Detection of malicious email attachments.
- Browser extension integration.
- Enhanced security reports and analytics.
- Continuous improvement of machine-learning models.

## ⚠️ Disclaimer

PhishGuard is an educational cybersecurity project developed for learning and demonstration purposes. Predictions are not guaranteed to identify every phishing attempt. Users should always exercise caution when opening links or interacting with suspicious emails.

## 👨‍💻 Author

**Developed by:** Krishna

**GitHub:** https://github.com/Krishna0x01

**Project:** PhishGuard – Phishing Detection System
