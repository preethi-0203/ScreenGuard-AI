RISK_SCORES = {
    "Non-sensitive": 0,
    "Email": 2,
    "Phone": 3,
    "Credential": 5
}


def calculate_risk(findings):

    if not findings:
        return {
            "score": 0,
            "level": "Low",
            "recommendation": "No sensitive information detected."
        }

    score = max(
        RISK_SCORES.get(item["type"], 0)
        for item in findings
    )

    if score >= 5:
        level = "Critical"
        recommendation = "Hide credentials immediately."
    elif score >= 3:
        level = "High"
        recommendation = "Consider hiding phone numbers."
    elif score >= 2:
        level = "Medium"
        recommendation = "Review exposed email addresses."
    else:
        level = "Low"
        recommendation = "No major action required."

    return {
        "score": score,
        "level": level,
        "recommendation": recommendation
    }


def mask_sensitive_text(text, findings):

    masked_text = text

    # Replace from end to start to preserve positions
    for item in sorted(findings, key=lambda x: x["start"], reverse=True):

        start = item["start"]
        end = item["end"]

        masked_text = (
            masked_text[:start]
            + "[MASKED]"
            + masked_text[end:]
        )

    return masked_text
