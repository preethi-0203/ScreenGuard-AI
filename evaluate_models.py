import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, ConfusionMatrixDisplay
)

df = pd.read_csv("data/screenguard_dataset.csv")

X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"],
    test_size=0.2,
    random_state=42,
    stratify=df["label"]
)

models = {
    "Logistic Regression": joblib.load("models/logistic_model.pkl"),
    "Random Forest": joblib.load("models/random_forest_model.pkl")
}

os.makedirs("evaluation", exist_ok=True)

results = []

for name, model in models.items():
    predictions = model.predict(X_test)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, average="macro", zero_division=0),
        "Recall": recall_score(y_test, predictions, average="macro", zero_division=0),
        "F1 Score": f1_score(y_test, predictions, average="macro", zero_division=0)
    })

    if name == "Logistic Regression":
        ConfusionMatrixDisplay.from_predictions(
            y_test, predictions,
            cmap="Blues",
            xticks_rotation=45
        )
        plt.title("Logistic Regression - Confusion Matrix")
        plt.tight_layout()
        plt.savefig("evaluation/confusion_matrix.png")
        plt.close()

results_df = pd.DataFrame(results)
print(results_df.to_string(index=False))

metrics = ["Accuracy", "Precision", "Recall", "F1 Score"]

results_df.set_index("Model")[metrics].plot(
    kind="bar", ylim=(0, 1.05), figsize=(9, 5)
)

plt.title("ScreenGuard AI - Model Comparison")
plt.ylabel("Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("evaluation/model_comparison.png")
plt.close()

print("\nEvaluation charts saved successfully!")
