
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt

from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    ConfusionMatrixDisplay
)

# LOAD DATASET
df = pd.read_csv("data/screenguard_dataset.csv")

X = df["text"]
y = df["label"]
groups = df["template_id"]

# SAME GROUP SPLIT AS TRAINING
splitter = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

train_indices, test_indices = next(
    splitter.split(X, y, groups)
)

X_test = X.iloc[test_indices]
y_test = y.iloc[test_indices]

# LOAD TRAINED MODELS
models = {
    "Logistic Regression": joblib.load(
        "models/logistic_model.pkl"
    ),
    "Random Forest": joblib.load(
        "models/random_forest_model.pkl"
    )
}

os.makedirs("evaluation", exist_ok=True)

results = []

# EVALUATE
for name, model in models.items():

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test, predictions,
        average="macro",
        zero_division=0
    )
    recall = recall_score(
        y_test, predictions,
        average="macro",
        zero_division=0
    )
    f1 = f1_score(
        y_test, predictions,
        average="macro",
        zero_division=0
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    })

    print("\n", "=" * 45)
    print(name)
    print("Accuracy:", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))
    print("F1 Score:", round(f1, 4))

    if name == "Logistic Regression":
        ConfusionMatrixDisplay.from_predictions(
            y_test,
            predictions,
            cmap="Blues",
            xticks_rotation=45
        )

        plt.title(
            "Logistic Regression - Confusion Matrix"
        )
        plt.tight_layout()
        plt.savefig(
            "evaluation/confusion_matrix.png"
        )
        plt.close()

# MODEL COMPARISON
results_df = pd.DataFrame(results)

print("\nFINAL MODEL COMPARISON")
print(results_df.to_string(index=False))

metrics = [
    "Accuracy",
    "Precision",
    "Recall",
    "F1 Score"
]

results_df.set_index("Model")[metrics].plot(
    kind="bar",
    ylim=(0, 1.05),
    figsize=(9, 5)
)

plt.title("ScreenGuard AI - Model Comparison")
plt.ylabel("Score")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "evaluation/model_comparison.png"
)
plt.close()

print("\nEvaluation charts saved successfully!")
