from detector import detect_sensitive_information
from risk_engine import calculate_risk, mask_sensitive_text


def test_email_detection():
    results = detect_sensitive_information("Email: student@example.com")
    assert any(item["type"] == "Email" for item in results)


def test_phone_detection():
    results = detect_sensitive_information("Phone: 0000001234")
    assert any(item["type"] == "Phone" for item in results)


def test_credential_detection():
    results = detect_sensitive_information("API_KEY=DEMO_SECRET_123")
    assert any(item["type"] == "Credential" for item in results)


def test_multiple_detection():
    text = "student@example.com 0000001234 API_KEY=DEMO_SECRET"
    results = detect_sensitive_information(text)
    assert len(results) == 3


def test_masking():
    text = "Email: student@example.com"
    results = detect_sensitive_information(text)
    masked = mask_sensitive_text(text, results)
    assert "student@example.com" not in masked
    assert "[MASKED]" in masked


def test_risk():
    findings = detect_sensitive_information("API_KEY=DEMO_SECRET")
    risk = calculate_risk(findings)
    assert risk["level"] == "Critical"
