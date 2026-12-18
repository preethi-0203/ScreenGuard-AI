
import pandas as pd
from pathlib import Path

data = []

# ---------------- EMAIL DATA ----------------

email_templates = [
    "Contact email: {}",
    "Please send the report to {}",
    "Registered email address: {}",
    "User email is {}",
    "Account notification sent to {}",
    "Email ID: {}",
    "Reach the person at {}",
    "Customer contact: {}",
    "Send confirmation to {}",
    "The registered address is {}"
]

names = [
    "student", "admin", "support", "manager", "teacher",
    "developer", "user", "office", "contact", "team",
    "employee", "customer", "staff", "hr", "service"
]

domains = [
    "example.com", "example.org", "test.com",
    "demo.org", "sample.net", "example.net"
]

for i in range(200):
    template_index = i % len(email_templates)
    email = f"{names[i % len(names)]}{i + 1:04d}@{domains[i % len(domains)]}"

    text = email_templates[template_index].format(email)

    data.append([
        text,
        "Email",
        f"email_{template_index}"
    ])


# ---------------- PHONE DATA ----------------

phone_templates = [
    "Contact number: {}",
    "Mobile number is {}",
    "Call this number: {}",
    "Customer phone: {}",
    "Registered mobile: {}",
    "Phone: {}",
    "Emergency contact: {}",
    "Telephone number: {}",
    "Reach me at {}",
    "User mobile number: {}"
]

for i in range(200):
    template_index = i % len(phone_templates)

    phone = f"0000{i:06d}"

    text = phone_templates[template_index].format(phone)

    data.append([
        text,
        "Phone",
        f"phone_{template_index}"
    ])


# ---------------- CREDENTIAL DATA ----------------

credential_templates = [
    "password=DEMO_PASS_{}",
    "API_KEY=DEMO_KEY_{}",
    "secret_token=DEMO_SECRET_{}",
    "access_token=DEMO_ACCESS_{}",
    "db_password=DEMO_DB_{}",
    "client_secret=DEMO_CLIENT_{}",
    "auth_token=DEMO_AUTH_{}",
    "private_key=DEMO_PRIVATE_{}",
    "service password: DEMO_SERVICE_{}",
    "login credential: DEMO_LOGIN_{}",
    "refresh_token=DEMO_REFRESH_{}",
    "secret_key=DEMO_SECRETKEY_{}",
    "passwd=DEMO_PASSWD_{}",
    "apikey=DEMO_API_{}",
    "pwd=DEMO_PWD_{}",
    "AWS access key: DEMO_AWS_{}",
    "Database password: DEMO_DATABASE_{}",
    "Authorization token: DEMO_AUTHZ_{}",
    "Application secret: DEMO_APP_{}",
    "Server credential: DEMO_SERVER_{}"
]

for i in range(200):
    template_index = i % len(credential_templates)

    value = f"{i + 1:05d}_SAMPLE_XYZ"

    text = credential_templates[template_index].format(value)

    data.append([
        text,
        "Credential",
        f"credential_{template_index}"
    ])


# ---------------- NON-SENSITIVE DATA ----------------

normal_templates = [
    "Meeting starts at {} AM in room {}",
    "Assignment deadline is {} December",
    "Student roll number is {}",
    "Order reference number: ORD{}",
    "Classroom is on floor {}",
    "Project version is 1.{}",
    "Attendance recorded for student {}",
    "Examination hall is {}",
    "Submit the report before {} PM",
    "Library closes at {} PM",
    "The password policy was updated yesterday",
    "API documentation is available in the portal",
    "The security team reviewed the application",
    "The access token process is explained in the manual",
    "The meeting room is number {}",
    "The software version is {}.{}.{}",
    "The assignment contains {} questions",
    "The server maintenance is scheduled for Sunday",
    "The class begins at {} AM",
    "The project deadline is {} January",
    "The username field is displayed on the login page",
    "The database contains {} student records",
    "The report was submitted successfully",
    "The account security policy was revised",
    "The application settings are available in the dashboard"
]

for i in range(200):
    template_index = i % len(normal_templates)
    template = normal_templates[template_index]

    values = [
        str((i * 17 + j * 31) % 999 + 1)
        for j in range(template.count("{}"))
    ]

    text = template.format(*values)

    # Unique harmless reference for every record
    text += f" (Record reference: REF{i + 1000})"

    data.append([
        text,
        "Non-sensitive",
        f"normal_{template_index}"
    ])


# ---------------- CREATE DATASET ----------------

df = pd.DataFrame(
    data,
    columns=["text", "label", "template_id"]
)

df = df.drop_duplicates(subset=["text"])

df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

Path("data").mkdir(exist_ok=True)

df.to_csv(
    "data/screenguard_dataset.csv",
    index=False
)


# ---------------- DATASET REPORT ----------------

print("\nDataset generated successfully!")

print("\nTotal examples:", len(df))

print("\nCategory distribution:")
print(df["label"].value_counts())

print("\nTemplate distribution:")
print(df.groupby("label")["template_id"].nunique())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nFirst 10 examples:")
print(df.head(10).to_string(index=False))
