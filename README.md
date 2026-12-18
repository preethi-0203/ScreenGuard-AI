# ScreenGuard AI



### AI-Powered Sensitive Information Detection and Risk Assessment System



## 1. Overview



ScreenGuard AI is a machine-learning-based application that detects potentially sensitive information in text before it is shared.



It identifies email addresses, phone numbers, passwords, API keys and other credential patterns using Regular Expressions (Regex) and Machine Learning.



The system assigns risk levels and generates a masked preview to help users review exposed information.



## 2. Features



\- Detect multiple sensitive items in one input.

\- Regex-based detection with exact text positions.

\- Machine Learning classification using TF-IDF.

\- Logistic Regression and Random Forest model comparison.

\- Risk assessment.

\- Automatic masking of detected information.

\- Download masked text.

\- Session-based scan history.

\- Model evaluation charts.

\- Automated testing using Pytest.



## 3. Technologies Used



\- Python

\- Pandas

\- Scikit-learn

\- Regular Expressions

\- Streamlit

\- Matplotlib

\- Joblib

\- Pytest



## 4. System Workflow



1\. User enters text into the application.

2\. Regex searches for known sensitive patterns.

3\. Machine Learning classifies the input when Regex finds no match.

4\. The risk engine assigns a risk level.

5\. Sensitive information is masked.

6\. The application displays the scan results.



## 5. Machine Learning



Two classification models are implemented:



\- Logistic Regression â€“ Primary prediction model.

\- Random Forest â€“ Comparison model.



TF-IDF converts text into numerical features.



The current synthetic dataset contains 200 examples across four categories:



| Category | Examples |

|---|---:|

| Email | 50 |

| Phone | 50 |

| Credential | 50 |

| Non-sensitive | 50 |



The dataset is divided into 80% training and 20% testing.



## 6. Risk Assessment



| Category | Risk |

|---|---|

| Non-sensitive | Low |

| Email | Medium |

| Phone | High |

| Credential | Critical |



These are configurable project-level risk rules.



## 7. Project Structure



```text

ScreenGuard-AI/

â”œâ”€â”€ app.py

â”œâ”€â”€ dataset\_generator.py

â”œâ”€â”€ train\_model.py

â”œâ”€â”€ evaluate\_models.py

â”œâ”€â”€ detector.py

â”œâ”€â”€ risk\_engine.py

â”œâ”€â”€ requirements.txt

â”œâ”€â”€ README.md

â”œâ”€â”€ .gitignore

â”œâ”€â”€ data/

â”œâ”€â”€ models/

â”œâ”€â”€ evaluation/

â””â”€â”€ tests/

&#x20;   â””â”€â”€ test\_detector.py

```



## 8. Installation



Clone the repository:



```bash

git clone https://github.com/YOUR\_USERNAME/ScreenGuard-AI.git

cd ScreenGuard-AI

```



Create and activate a virtual environment:



```powershell

python -m venv venv

.\\venv\\Scripts\\Activate.ps1

```



Install dependencies:



```powershell

pip install -r requirements.txt

```



## 9. Run the Application



Generate the dataset:



```powershell

python dataset\_generator.py

```



Train the models:



```powershell

python train\_model.py

```



Generate evaluation charts:



```powershell

python evaluate\_models.py

```



Start the application:



```powershell

python -m streamlit run app.py

```



## 10. Run Tests



```powershell

python -m pytest tests/ -v

```



## 11. Limitations



\- The current dataset is small and synthetic.

\- High synthetic test accuracy does not guarantee real-world performance.

\- Regex may miss unfamiliar credential formats.

\- Machine Learning can produce false positives and false negatives.

\- Phone detection currently uses a simple 10-digit pattern.

\- The application scans pasted text; it does not block live screen sharing.



## 12. Future Enhancements



\- Screenshot text extraction using OCR.

\- Automatic screenshot blurring.

\- Live screen monitoring.

\- Meeting platform integration.

\- Larger and more diverse evaluation datasets.



## 13. Project Goal



To help users identify and review sensitive information before sharing text or screen content.



