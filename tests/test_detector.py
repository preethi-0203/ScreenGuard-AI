
import pytest

from detector import detect_sensitive_information
from risk_engine import calculate_risk, mask_sensitive_text


# 1. Basic detection tests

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


# 2. Advanced detection tests

def test_github_token_detection():
    text = "Token: ghp_abcdefghijklmnopqrstuvwxyz123456"
    results = detect_sensitive_information(text)
    assert any(item["type"] == "Credential" for item in results)


def test_password_detection():
    text = "password=DemoPass123"
    results = detect_sensitive_information(text)
    assert any(item["type"] == "Credential" for item in results)


def test_indian_phone_detection():
    text = "Contact: +91 98765 43210"
    results = detect_sensitive_information(text)
    assert any(item["type"] == "Phone" for item in results)


# 3. Input validation tests

def test_empty_input():
    assert detect_sensitive_information("") == []


def test_whitespace_input():
    assert detect_sensitive_information("   ") == []


def test_invalid_input():
    with pytest.raises(TypeError):
        detect_sensitive_information(None)


# 4. Position validation

def test_detection_positions():
    text = "Email: student@example.com"
    results = detect_sensitive_information(text)

    email = next(
        item for item in results
        if item["type"] == "Email"
    )

    assert text[email["start"]:email["end"]] == "student@example.com"


# 5. Masking tests

def test_masking():
    text = "Email: student@example.com"
    results = detect_sensitive_information(text)

    masked = mask_sensitive_text(text, results)

    assert "student@example.com" not in masked
    assert "[MASKED]" in masked


def test_multiple_sensitive_values_are_masked():
    text = "student@example.com API_KEY=DEMO_SECRET"
    results = detect_sensitive_information(text)

    masked = mask_sensitive_text(text, results)

    assert "student@example.com" not in masked
    assert "DEMO_SECRET" not in masked


# 6. Risk tests

def test_risk():
    findings = detect_sensitive_information("API_KEY=DEMO_SECRET")
    risk = calculate_risk(findings)

    assert risk["level"] == "Critical"


def test_empty_findings_have_low_risk():
    risk = calculate_risk([])

    assert risk["level"] == "Low"

# Real-world style validation tests

def test_phone_with_country_code():
    results = detect_sensitive_information(
        "Contact me at +91 98765 43210"
    )
    assert any(item["type"] == "Phone" for item in results)


def test_phone_with_hyphens():
    results = detect_sensitive_information(
        "Mobile: 98765-43210"
    )
    assert any(item["type"] == "Phone" for item in results)


def test_email_inside_sentence():
    results = detect_sensitive_information(
        "Send the report to preethi.demo@example.com"
    )
    assert any(item["type"] == "Email" for item in results)


def test_github_token_format():
    results = detect_sensitive_information(
        "Token: ghp_abcdefghijklmnopqrstuvwxyz123456"
    )
    assert any(item["type"] == "Credential" for item in results)


def test_multiple_sensitive_values():
    results = detect_sensitive_information(
        "Email: student@example.com, Phone: +91 98765 43210"
    )
    assert len(results) == 2


def test_normal_security_sentence():
    results = detect_sensitive_information(
        "The password policy and API documentation are available."
    )
    assert results == []


def test_normal_classroom_sentence():
    results = detect_sensitive_information(
        "The project meeting starts at 10 AM in classroom 204."
    )
    assert results == []
