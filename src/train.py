"""
Training script for the Iris classification project.

Run from the project root with:
    python -m src.train
"""

from pathlib import Path

import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

from .config import (
    DECISION_TREE_PARAMS,
    KNN_PARAMS,
    LOGISTIC_REGRESSION_PARAMS,
    MODELS_DIR,
    RANDOM_STATE,
    TEST_SIZE,
)
from .utils import ensure_directory, load_iris_data, print_model_evaluation, compare_models, save_confusion_matrix


def train_and_evaluate_models():
    """Train the three baseline models and return comparison results."""
    ensure_directory(MODELS_DIR, Path("results") / "figures")

    df, X, y = load_iris_data()
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y_encoded,
    )

    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=LOGISTIC_REGRESSION_PARAMS["max_iter"],
            random_state=LOGISTIC_REGRESSION_PARAMS["random_state"],
        ),
        "k-NN (k=3)": KNeighborsClassifier(
            n_neighbors=KNN_PARAMS["n_neighbors"],
        ),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=DECISION_TREE_PARAMS["max_depth"],
            random_state=DECISION_TREE_PARAMS["random_state"],
        ),
    }

    results = {}
    predictions = {}

    print("=" * 70)
    print("IRIS TRAINING RUN")
    print("=" * 70)
    print(f"Dataset shape: {df.shape}")
    print(f"Train samples: {X_train.shape[0]}")
    print(f"Test samples: {X_test.shape[0]}")

    for model_name, model in models.items():
        print("\n" + "-" * 70)
        print(f"Training: {model_name}")
        print("-" * 70)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        predictions[model_name] = y_pred

        metrics = print_model_evaluation(
            y_test,
            y_pred,
            model_name,
            labels=label_encoder.classes_,
        )
        results[model_name] = metrics

    comparison_df = compare_models(results)

    best_model_name = max(results, key=lambda name: results[name]["accuracy"])
    best_model = models[best_model_name]
    best_predictions = predictions[best_model_name]

    model_file = MODELS_DIR / "best_iris_model.joblib"
    encoder_file = MODELS_DIR / "label_encoder.joblib"

    joblib.dump(best_model, model_file)
    joblib.dump(label_encoder, encoder_file)

    save_confusion_matrix(
        y_test,
        best_predictions,
        labels=label_encoder.classes_,
        title=f"{best_model_name} - Confusion Matrix",
        save_path=Path("results") / "figures" / "best_model_confusion_matrix.png",
    )

    print("\n" + "=" * 70)
    print(f"Best model: {best_model_name}")
    print(f"Saved model: {model_file}")
    print(f"Saved encoder: {encoder_file}")
    print("=" * 70)

    return {
        "results": results,
        "comparison": comparison_df,
        "best_model_name": best_model_name,
        "model_file": model_file,
        "encoder_file": encoder_file,
    }


def main():
    """Entry point for manual training."""
    train_and_evaluate_models()


if __name__ == "__main__":
    main()