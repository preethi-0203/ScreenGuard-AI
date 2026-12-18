import pandas as pd
import random

random.seed(42)

data = []

# EMAIL DATA
names = ["student", "admin", "support", "manager", "teacher",
         "developer", "user", "office", "contact", "team"]

domains = ["example.com", "example.org", "test.com",
           "demo.org", "sample.net"]

for i in range(50):
    email = f"{names[i % 10]}{i + 1:02d}@{domains[i % 5]}"
    data.append([f"Contact email: {email}", "Email"])


# PHONE DATA (synthetic examples)
for i in range(50):
    phone = f"{i:010d}"
    data.append([f"Contact number: {phone}", "Phone"])


# CREDENTIAL DATA (fake demonstration values)
templates = [
    "password=DEMO_PASS_{}",
    "API_KEY=DEMO_KEY_{}",
    "secret_token=DEMO_SECRET_{}",
    "access_token=DEMO_ACCESS_{}",
    "db_password=DEMO_DB_{}",
    "client_secret=DEMO_CLIENT_{}",
    "login credential: DEMO_LOGIN_{}",
    "private_key=DEMO_PRIVATE_{}",
    "auth_token=DEMO_AUTH_{}",
    "service password: DEMO_SERVICE_{}"
]

for i in range(50):
    template = templates[i % len(templates)]
    text = template.format(f"{i + 1:04d}_XYZ")
    data.append([text, "Credential"])


# NON-SENSITIVE DATA
normal_templates = [
    "Meeting starts at 10 AM in room {}",
    "Assignment deadline is {} December",
    "Student roll number is {}",
    "Order reference number: ORD{}",
    "Classroom is on floor {}",
    "Project version is 1.{}",
    "Attendance recorded for student {}",
    "Examination hall is {}",
    "Submit the report before {} PM",
    "Library closes at {} PM"
]

for i in range(50):
    template = normal_templates[i % len(normal_templates)]
    text = template.format(i + 1)
    data.append([text, "Non-sensitive"])


# CREATE DATASET
df = pd.DataFrame(data, columns=["text", "label"])

# SHUFFLE DATA
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# SAVE DATASET
df.to_csv("data/screenguard_dataset.csv", index=False)

print("Dataset generated successfully!")
print("Total examples:", len(df))
print("\nCategory distribution:")
print(df["label"].value_counts())
print("\nFirst five examples:")
print(df.head())

