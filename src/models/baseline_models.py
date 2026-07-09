import pandas as pd
import numpy as np
import yaml
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)

# Load configuration
with open("config/params.yaml", "r") as f:
    config = yaml.safe_load(f)

# Set paths
PROCESSED_DATA_PATH = Path(config["paths"]["processed_data"])
MODELS_PATH = Path(config["paths"]["models"])
MODELS_PATH.mkdir(parents=True, exist_ok=True)


def load_processed_data(dataset_name: str) -> pd.DataFrame:
    """Load processed dataset."""
    file_path = PROCESSED_DATA_PATH / f"{dataset_name}_processed.csv"
    if not file_path.exists():
        raise FileNotFoundError(
            f"Processed dataset {dataset_name} not found in {PROCESSED_DATA_PATH}"
        )
    return pd.read_csv(file_path)


def split_data(df: pd.DataFrame, target_col: str) -> tuple:
    """Split dataset into features (X) and target (y), then into train/test sets."""
    X = df.drop(columns=[target_col])
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=config["preprocessing"]["test_size"],
        random_state=config["preprocessing"]["random_state"],
        stratify=y,  # Preserve class distribution
    )
    return X_train, X_test, y_train, y_test


def train_random_forest(
    X_train: pd.DataFrame, y_train: pd.Series
) -> RandomForestClassifier:
    """Train a Random Forest classifier."""
    params = config["models"]["random_forest"]
    model = RandomForestClassifier(**params)
    model.fit(X_train, y_train)
    return model


def train_isolation_forest(X_train: pd.DataFrame) -> IsolationForest:
    """Train an Isolation Forest model for anomaly detection."""
    params = config["models"]["isolation_forest"]
    model = IsolationForest(**params)
    model.fit(X_train)
    return model


def train_decision_tree(
    X_train: pd.DataFrame, y_train: pd.Series
) -> DecisionTreeClassifier:
    """Train a Decision Tree classifier."""
    params = config["models"]["decision_tree"]
    model = DecisionTreeClassifier(**params)
    model.fit(X_train, y_train)
    return model


def train_knn(X_train: pd.DataFrame, y_train: pd.Series) -> KNeighborsClassifier:
    """Train a K-Nearest Neighbors classifier."""
    params = config["models"]["knn"]
    model = KNeighborsClassifier(**params)
    model.fit(X_train, y_train)
    return model


def evaluate_model(model, X_test: pd.DataFrame, y_test: pd.Series) -> dict:
    """Evaluate a classification model and return metrics."""
    y_pred = model.predict(X_test)

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, average="weighted"),
        "recall": recall_score(y_test, y_pred, average="weighted"),
        "f1_score": f1_score(y_test, y_pred, average="weighted"),
        "confusion_matrix": confusion_matrix(y_test, y_pred),
        "classification_report": classification_report(y_test, y_pred),
    }
    return metrics


def save_model(model, model_name: str) -> None:
    """Save a trained model to the models directory."""
    output_path = MODELS_PATH / f"{model_name}.pkl"
    joblib.dump(model, output_path)
    print(f"Model saved to {output_path}")


def train_and_evaluate(dataset_name: str, target_col: str) -> None:
    """Train and evaluate baseline models for a dataset."""
    # Load and split data
    df = load_processed_data(dataset_name)
    X_train, X_test, y_train, y_test = split_data(df, target_col)

    # Train models
    models = {
        "random_forest": train_random_forest(X_train, y_train),
        "decision_tree": train_decision_tree(X_train, y_train),
        "knn": train_knn(X_train, y_train),
        "isolation_forest": train_isolation_forest(X_train),  # Unsupervised
    }

    # Evaluate and save models
    results = {}
    for name, model in models.items():
        if name != "isolation_forest":  # Isolation Forest is unsupervised
            metrics = evaluate_model(model, X_test, y_test)
            results[name] = metrics
        save_model(model, f"{name}_{dataset_name}")

    # Print results
    for model_name, metrics in results.items():
        print(f"\n--- {model_name.upper()} ---")
        print(f"Accuracy: {metrics['accuracy']:.4f}")
        print(f"Precision: {metrics['precision']:.4f}")
        print(f"Recall: {metrics['recall']:.4f}")
        print(f"F1-Score: {metrics['f1_score']:.4f}")
        print("\nConfusion Matrix:")
        print(metrics["confusion_matrix"])
        print("\nClassification Report:")
        print(metrics["classification_report"])


if __name__ == "__main__":
    # Example usage
    datasets = [
        {"name": "NSL-KDD", "target_col": "label"},  # Replace with your target column
        {"name": "CIC-IDS2017", "target_col": "Label"},
    ]
    for dataset in datasets:
        try:
            train_and_evaluate(dataset["name"], dataset["target_col"])
        except Exception as e:
            print(f"Error processing {dataset['name']}: {e}")
