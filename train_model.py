
import pandas as pd
import joblib
import os

from sklearn.model_selection import StratifiedGroupKFold
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# LOAD DATASET
df = pd.read_csv("data/screenguard_dataset.csv")

X = df["text"]
y = df["label"]
groups = df["template_id"]

# GROUP-BASED TRAIN-TEST SPLIT
splitter = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

train_indices, test_indices = next(
    splitter.split(X, y, groups)
)

X_train = X.iloc[train_indices]
X_test = X.iloc[test_indices]
y_train = y.iloc[train_indices]
y_test = y.iloc[test_indices]

assert set(groups.iloc[train_indices]).isdisjoint(
    set(groups.iloc[test_indices])
)

print("\nDATASET INFORMATION")
print("Total records:", len(df))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Template overlap:", len(
    set(groups.iloc[train_indices]) &
    set(groups.iloc[test_indices])
))

# COMBINE WORD AND CHARACTER FEATURES
def create_features():
    return FeatureUnion([
        (
            "word_features",
            TfidfVectorizer(
                analyzer="word",
                ngram_range=(1, 2),
                sublinear_tf=True
            )
        ),
        (
            "character_features",
            TfidfVectorizer(
                analyzer="char",
                ngram_range=(2, 5),
                sublinear_tf=True
            )
        )
    ])

# MODELS
logistic_model = Pipeline([
    ("features", create_features()),
    ("classifier", LogisticRegression(
        max_iter=2000,
        class_weight="balanced"
    ))
])

random_forest_model = Pipeline([
    ("features", create_features()),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42
    ))
])

models = [
    ("Logistic Regression", logistic_model),
    ("Random Forest", random_forest_model)
]

os.makedirs("models", exist_ok=True)

# TRAIN AND EVALUATE
for name, model in models:
    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print("Accuracy:", round(
        accuracy_score(y_test, predictions), 4
    ))
    print("Precision:", round(
        precision_score(
            y_test, predictions,
            average="macro", zero_division=0
        ), 4
    ))
    print("Recall:", round(
        recall_score(
            y_test, predictions,
            average="macro", zero_division=0
        ), 4
    ))
    print("F1 Score:", round(
        f1_score(
            y_test, predictions,
            average="macro", zero_division=0
        ), 4
    ))

    print("\nClassification Report:")
    print(classification_report(
        y_test, predictions, zero_division=0
    ))

    filename = (
        "models/logistic_model.pkl"
        if name == "Logistic Regression"
        else "models/random_forest_model.pkl"
    )

    joblib.dump(model, filename)

print("\nBoth improved models trained and saved!")
