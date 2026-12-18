import re
import joblib

MODEL_PATH = "models/logistic_model.pkl"

model = joblib.load(MODEL_PATH)

PATTERNS = {
    "Email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "Phone": r"(?<!\d)\d{10}(?!\d)",
    "Credential": r"(?i)\b(password|passwd|api_key|secret_token|access_token|client_secret|db_password|auth_token|private_key)\s*[:=]\s*\S+"
}

RISK_LEVELS = {
    "Email": "Medium",
    "Phone": "High",
    "Credential": "Critical",
    "Non-sensitive": "Low"
}


def detect_sensitive_information(text):

    findings = []

    # Step 1: Regex detection
    for category, pattern in PATTERNS.items():

        for match in re.finditer(pattern, text):

            findings.append({
                "type": category,
                "value": match.group(),
                "start": match.start(),
                "end": match.end(),
                "risk": RISK_LEVELS[category],
                "method": "Regex"
            })

    # Step 2: ML classification
    prediction = model.predict([text])[0]

    # Step 3: Add ML result only if regex found nothing
    if not findings and prediction != "Non-sensitive":

        findings.append({
            "type": prediction,
            "value": text,
            "start": 0,
            "end": len(text),
            "risk": RISK_LEVELS[prediction],
            "method": "Machine Learning"
        })

    return findings


if __name__ == "__main__":

    sample = """
    Contact: student@example.com
    Phone: 0000001234
    API_KEY=DEMO_SECRET_123
    """

    results = detect_sensitive_information(sample)

    for item in results:
        print(item)
