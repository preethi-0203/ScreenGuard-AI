import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# Load dataset
df = pd.read_csv("data/screenguard_dataset.csv")

X = df["text"]
y = df["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

os.makedirs("models", exist_ok=True)

# Model 1: Logistic Regression
logistic_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

logistic_model.fit(X_train, y_train)

# Model 2: Random Forest
random_forest_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", RandomForestClassifier(
        n_estimators=100, random_state=42
    ))
])

random_forest_model.fit(X_train, y_train)

# Evaluate models
for name, model in [
    ("Logistic Regression", logistic_model),
    ("Random Forest", random_forest_model)
]:
    predictions = model.predict(X_test)

    print("\n", "=" * 45)
    print(name)
    print("Accuracy:", round(accuracy_score(y_test, predictions), 4))
    print(classification_report(y_test, predictions, zero_division=0))

# Save models
joblib.dump(logistic_model, "models/logistic_model.pkl")
joblib.dump(random_forest_model, "models/random_forest_model.pkl")

print("\nBoth models trained and saved successfully!")
