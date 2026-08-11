"""
Detection Models - Main model management class for ACDS
"""

import pandas as pd
import numpy as np
import yaml
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)

from .baseline_models import (
    train_random_forest,
    train_isolation_forest,
    train_decision_tree,
    train_knn,
    evaluate_model,
    save_model,
)


class DetectionModels:
    """Main class for managing detection models"""
    
    def __init__(self, config_path: str = "config/params.yaml"):
        """Initialize detection models with configuration"""
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        self.models = {}
        self.results = {}
        self.best_model_name = None
        self.best_score = 0
        
        # Set paths
        self.models_path = Path(self.config["paths"]["models"])
        self.models_path.mkdir(parents=True, exist_ok=True)
    
    def initialize_models(self):
        """Initialize all model instances"""
        self.models = {
            "random_forest": RandomForestClassifier(**self.config["models"]["random_forest"]),
            "decision_tree": DecisionTreeClassifier(**self.config["models"]["decision_tree"]),
            "knn": KNeighborsClassifier(**self.config["models"]["knn"]),
            "isolation_forest": IsolationForest(**self.config["models"]["isolation_forest"]),
        }
    
    def train_model(self, model_name: str, X_train: np.ndarray, y_train: np.ndarray):
        """Train a single model"""
        if model_name not in self.models:
            raise ValueError(f"Model {model_name} not initialized")
        
        model = self.models[model_name]
        
        if model_name == "isolation_forest":
            model.fit(X_train)
        else:
            model.fit(X_train, y_train)
        
        return model
    
    def evaluate_model(self, model_name: str, X_test: np.ndarray, y_test: np.ndarray) -> dict:
        """Evaluate a single model and return metrics"""
        if model_name not in self.models:
            raise ValueError(f"Model {model_name} not found")
        
        model = self.models[model_name]
        
        if model_name == "isolation_forest":
            # For isolation forest, predictions are -1 (anomaly) or 1 (normal)
            y_pred = model.predict(X_test)
            y_pred = np.where(y_pred == -1, 1, 0)  # Convert to binary (1=attack, 0=normal)
        else:
            y_pred = model.predict(X_test)
        
        metrics = {
            "accuracy": accuracy_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred, average="weighted", zero_division=0),
            "recall": recall_score(y_test, y_pred, average="weighted", zero_division=0),
            "f1_score": f1_score(y_test, y_pred, average="weighted", zero_division=0),
            "confusion_matrix": confusion_matrix(y_test, y_pred),
            "classification_report": classification_report(y_test, y_pred),
        }
        
        self.results[model_name] = metrics
        
        # Track best model
        if metrics["f1_score"] > self.best_score:
            self.best_score = metrics["f1_score"]
            self.best_model_name = model_name
        
        return metrics
    
    def train_all_models(self, X_train: np.ndarray, y_train: np.ndarray,
                        X_test: np.ndarray, y_test: np.ndarray) -> pd.DataFrame:
        """Train and evaluate all models"""
        summary_data = []
        
        for model_name in self.models.keys():
            # Train model
            self.train_model(model_name, X_train, y_train)
            
            # Evaluate model
            metrics = self.evaluate_model(model_name, X_test, y_test)
            
            # Save model
            model_path = self.models_path / f"{model_name}.pkl"
            joblib.dump(self.models[model_name], model_path)
            
            # Add to summary
            summary_data.append({
                "model": model_name,
                "accuracy": metrics["accuracy"],
                "precision": metrics["precision"],
                "recall": metrics["recall"],
                "f1_score": metrics["f1_score"],
            })
        
        summary_df = pd.DataFrame(summary_data)
        summary_df = summary_df.sort_values("f1_score", ascending=False)
        
        return summary_df
    
    def get_best_model(self):
        """Get the best performing model"""
        if self.best_model_name is None:
            raise ValueError("No models have been trained yet")
        return self.models[self.best_model_name]
    
    def load_model(self, model_name: str):
        """Load a saved model"""
        model_path = self.models_path / f"{model_name}.pkl"
        if not model_path.exists():
            raise FileNotFoundError(f"Model {model_name} not found at {model_path}")
        
        self.models[model_name] = joblib.load(model_path)
        return self.models[model_name]
