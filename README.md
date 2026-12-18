# 🛡️ ScreenGuard AI
### AI-Powered Sensitive Information Detection and Risk Assessment System

ScreenGuard AI is a Python-based security application that identifies potentially exposed sensitive information in text, evaluates security risks, and automatically masks detected values to help prevent accidental information disclosure.

## 🎯 Project Objective

People may accidentally expose personal information, passwords, API keys, and other confidential data while sharing text, documents, or messages.

ScreenGuard AI provides a simple interface to identify common sensitive information, assess its risk level, and generate a protected version of the submitted text.

## ✨ Key Features

- **Email Detection:** Identifies email addresses.
- **Phone Detection:** Detects phone numbers, including common Indian formats.
- **Credential Detection:** Identifies password assignments, API keys, and supported token patterns.
- **Machine Learning Classification:** Uses Logistic Regression with TF-IDF features and Random Forest for model comparison.
- **Risk Assessment:** Assigns risk levels based on detected information.
- **Automatic Masking:** Replaces detected sensitive values with `[MASKED]`.
- **Scan History:** Maintains session-based activity records without storing original input text or detected values.
- **CSV Export:** Allows users to download scan history.
- **Model Evaluation:** Displays accuracy, precision, recall, F1-score, and evaluation charts.

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| Scikit-learn | Machine learning |
| TF-IDF | Text feature extraction |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Regular Expressions | Pattern-based detection |
| Matplotlib | Evaluation visualizations |
| Pytest | Automated testing |
| Joblib | Model persistence |

## 🏗️ System Workflow

1. User enters text into the application.
2. The detector checks for supported sensitive information patterns.
3. Machine learning classification is used as a fallback when regex detection finds no match.
4. The risk engine determines the risk level.
5. Sensitive values are masked automatically.
6. The application displays the findings and protected text.
7. Scan metadata is stored in session history.

## 🤖 Machine Learning Models

**Logistic Regression**
- Primary classification model.
- Uses TF-IDF text features.

**Random Forest**
- Comparison classification model.
- Evaluated using the same group-based dataset split.

### Evaluation Results

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 100% | 100% |
| Precision | 100% | 100% |
| Recall | 100% | 100% |
| F1 Score | 100% | 100% |

*Important: These are results from a synthetic, group-based test dataset. They do not establish real-world detection accuracy.*

## 📊 Dataset Information

The project uses a generated dataset containing 800 examples.

| Category | Records |
|---|---:|
| Email | 200 |
| Phone | 200 |
| Credential | 200 |
| Non-sensitive | 200 |
| **Total** | **800** |

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/preethi-0203/ScreenGuard-AI.git
cd ScreenGuard-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🧪 Run Automated Tests

```bash
python -m pytest tests/ -v
```

Current test result: **22 tests passed**.

## ⚠️ Security Limitations

- Detection is limited to supported patterns and formats.
- False positives and false negatives are possible.
- Machine learning evaluation currently uses synthetic data.
- The application scans pasted text only.
- It does not monitor or block live screen sharing.
- Risk scores are application-defined estimates.
- Scan history is session-based and is not permanent storage.

## 🚀 Future Enhancements

- Screenshot-based sensitive information detection.
- OCR-based text extraction.
- Support for additional credential and secret formats.
- Improved evaluation using realistic, safely anonymized datasets.
- More advanced privacy-preserving security features.

## 👩‍💻 Developer

**Preethi C M**

B.Tech – Artificial Intelligence and Machine Learning

Sri Shakthi Institute of Engineering and Technology

## 📄 License

This project is developed for educational and portfolio purposes.
