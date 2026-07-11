# AI Powered Phishing Website Detection System

A Machine Learning and Cybersecurity-based web application that detects whether a website URL is **Safe** or **Phishing** using URL feature extraction, domain analysis, and a trained Random Forest classifier.

---

## Overview

This project analyzes a given website URL by extracting multiple security-related features and uses a trained Machine Learning model to predict whether the website is legitimate or phishing.

The application also performs additional cybersecurity checks such as HTTPS verification, IP address detection, domain information retrieval, suspicious keyword detection, and generates a security report with recommendations.

---

## Features

- Machine Learning-based URL Classification
- Random Forest Classifier
- URL Feature Extraction
- Domain Information Analysis
- HTTPS Detection
- IP Address Detection
- Suspicious Keyword Detection
- Security Score Generation
- Confidence Score
- Website Information Lookup
- Security Recommendations
- Responsive Flask Web Interface

---

## Technologies Used

### Backend
- Python
- Flask
- Pandas
- Scikit-learn
- Joblib

### Frontend
- HTML5
- CSS3
- Jinja2 Templates

### Machine Learning
- Random Forest Classifier

---

## Project Structure

```text
AI-Phishing-Detection-System/
│
├── ai/
│   ├── final_dataset.py
│   ├── preprocess.py
│   ├── train_model.py
│   └── predict.py
│
├── services/
│   ├── feature_extractor.py
│   ├── predictor.py
│   ├── decision_engine.py
│   ├── website_info.py
│   ├── domain_features.py
│   ├── keyword_features.py
│   ├── url_features.py
│   └── url_analyzer.py
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
│
├── dataset/
│   └── README.md
│
├── model/
│   └── README.md
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Dataset & Trained Model

The dataset and trained model are not included in this repository because they exceed GitHub's file size limit.

Download them from Google Drive:

**Google Drive**

https://drive.google.com/drive/folders/13X3nko9IFkk5Togfj4D1o10DiK3ZgmYS

After downloading, place the folders in the project directory:

```text
AI-Phishing-Detection-System/
│
├── dataset/
└── model/
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Phishing-Detection-System.git

cd AI-Phishing-Detection-System
```

### Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## Machine Learning Pipeline

1. Dataset Collection
2. Dataset Cleaning
3. Feature Extraction
4. Dataset Preprocessing
5. Model Training
6. Model Evaluation
7. URL Prediction
8. Security Decision Engine
9. Result Generation

---

## Security Checks Performed

- URL Length Analysis
- HTTPS Verification
- IP Address Detection
- Domain Age Analysis
- Registrar Information
- Special Character Analysis
- Suspicious Keyword Detection
- Subdomain Analysis
- Domain Entropy Analysis
- AI-based Phishing Prediction

---

## Future Improvements

- WHOIS API Integration
- VirusTotal API Support
- Google Safe Browsing API
- QR Code Phishing Detection
- Email Phishing Detection
- Browser Extension
- Deep Learning Models
- Live Threat Intelligence Integration

---

## Contributors

**Gayatri Narsale**
- Cybersecurity Analysis
- Backend Development
- Frontend Development


**Chaitanya Gaikwad**
- Project Collaboration
- Development Support
- Machine Learning
- Testing

---

## License

This project is developed for educational purposes and cybersecurity learning.

---

## Acknowledgements

Special thanks to our mentors and the HackHalt Internship Program for providing guidance and the opportunity to work on this project.