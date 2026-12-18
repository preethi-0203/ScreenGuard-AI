
import re
import joblib

MODEL_PATH = "models/logistic_model.pkl"

model = joblib.load(MODEL_PATH)

RISK_LEVELS = {
    "Email": "Medium",
    "Phone": "High",
    "Credential": "Critical",
    "Non-sensitive": "Low"
}

# Specific patterns are checked before general patterns.
PATTERNS = {
    "Credential": [
        # Private key blocks
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",

        # Common API token formats
        r"\bAKIA[0-9A-Z]{16}\b",
        r"\bgh[pousr]_[A-Za-z0-9]{20,}\b",
        r"\bgithub_pat_[A-Za-z0-9_]{20,}\b",
        r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",

        # JWT tokens
        r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b",

        # Credential assignments
        r"(?i)\b(?:password|passwd|pwd|api_key|apikey|secret|secret_key|secret_token|access_token|refresh_token|client_secret|db_password|auth_token|private_key)\s*[:=]\s*[\"']?[^\"'\s,;]+"
    ],

    "Email": [
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    ],

    "Phone": [
        # Indian phone numbers with optional +91 and separators
        r"(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)",

        # Generic 10-digit numbers (keeps compatibility with old tests)
        r"(?<!\d)\d{10}(?!\d)"
    ]
}


def detect_sensitive_information(text):

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        return []

    findings = []

    # Step 1: Regex-based detection
    for category, patterns in PATTERNS.items():

        for pattern in patterns:

            for match in re.finditer(pattern, text):

                findings.append({
                    "type": category,
                    "value": match.group(),
                    "start": match.start(),
                    "end": match.end(),
                    "risk": RISK_LEVELS[category],
                    "method": "Regex"
                })

    # Step 2: Remove duplicate and overlapping matches
    findings.sort(
        key=lambda item: (
            item["start"],
            -(item["end"] - item["start"])
        )
    )

    filtered_findings = []

    for finding in findings:

        overlaps = any(
            finding["start"] < existing["end"]
            and finding["end"] > existing["start"]
            for existing in filtered_findings
        )

        if not overlaps:
            filtered_findings.append(finding)

    findings = filtered_findings

    # Step 3: ML classification only when regex finds nothing
    if not findings:

        try:
            prediction = model.predict([text])[0]

            if prediction in RISK_LEVELS and prediction != "Non-sensitive":

                findings.append({
                    "type": prediction,
                    "value": text,
                    "start": 0,
                    "end": len(text),
                    "risk": RISK_LEVELS[prediction],
                    "method": "Machine Learning"
                })

        except Exception as error:
            print(f"ML prediction warning: {error}")

    return findings


if __name__ == "__main__":

    sample = """
    Contact: student@example.com
    Phone: +91 98765 43210
    API_KEY=DEMO_SECRET_123
    GitHub token: ghp_abcdefghijklmnopqrstuvwxyz123456
    password=DemoPass123
    Room number: 204
    """

    results = detect_sensitive_information(sample)

    for item in results:
        print({
            **item,
            "value": "[HIDDEN]"
        })
