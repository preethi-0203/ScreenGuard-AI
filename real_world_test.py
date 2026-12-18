
from detector import detect_sensitive_information
from risk_engine import mask_sensitive_text

test_cases = [
    (
        "Indian phone with country code",
        "Contact me at +91 98765 43210"
    ),
    (
        "Phone with separators",
        "Mobile: 98765-43210"
    ),
    (
        "Email inside a sentence",
        "Please send the report to preethi.demo@example.com"
    ),
    (
        "API key",
        "API_KEY=DEMO_API_KEY_123456"
    ),
    (
        "Password",
        "password=DemoPassword123"
    ),
    (
        "GitHub token format",
        "Token: ghp_abcdefghijklmnopqrstuvwxyz123456"
    ),
    (
        "Multiple sensitive values",
        "Email: student@example.com, Phone: +91 98765 43210"
    ),
    (
        "Normal security-related sentence",
        "The password policy and API documentation are available in the portal."
    ),
    (
        "Normal classroom text",
        "The project meeting starts at 10 AM in classroom 204."
    )
]

print("\nSCREEN GUARD AI - REAL WORLD TESTING")
print("=" * 55)

for name, text in test_cases:
    findings = detect_sensitive_information(text)
    masked_text = mask_sensitive_text(text, findings)

    print(f"\nTEST: {name}")
    print("Detected categories:",
          [item["type"] for item in findings] or "None")
    print("Detection methods:",
          [item["method"] for item in findings] or "None")
    print("Masked text:", masked_text)

print("\nREAL-WORLD TESTING COMPLETED")
