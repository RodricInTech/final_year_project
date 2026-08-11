"""
Ensemble Models Module for ACDS
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import VotingClassifier, StackingClassifier, BaggingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib
from pathlib import Path


class EnsembleModels:
    """Ensemble model implementations for improved detection"""
    
    def __init__(self, config_path: str = "config/params.yaml"):
        """Initialize ensemble models with configuration"""
        import yaml
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        self.models_path = Path(self.config["paths"]["models"])
        self.models_path.mkdir(parents=True, exist_ok=True)
        
        self.ensemble_models = {}
    
    def create_voting_ensemble(self, base_models: dict, voting: str = "soft") -> VotingClassifier:
        """
        Create a voting ensemble classifier
        
        Args:
            base_models: Dictionary of model name to model instance
            voting: 'hard' or 'soft' voting
        
        Returns:
            VotingClassifier instance
        """
        estimators = [(name, model) for name, model in base_models.items()]
        ensemble = VotingClassifier(estimators=estimators, voting=voting)
        return ensemble
    
    def create_stacking_ensemble(self, base_models: dict, 
                                meta_estimator = None) -> StackingClassifier:
        """
        Create a stacking ensemble classifier
        
        Args:
            base_models: Dictionary of model name to model instance
            meta_estimator: Meta-learner (default: LogisticRegression)
        
        Returns:
            StackingClassifier instance
        """
        if meta_estimator is None:
            meta_estimator = LogisticRegression(max_iter=1000)
        
        estimators = [(name, model) for name, model in base_models.items()]
        ensemble = StackingClassifier(estimators=estimators, 
                                      final_estimator=meta_estimator,
                                      cv=5)
        return ensemble
    
    def create_bagging_ensemble(self, base_model, n_estimators: int = 10) -> BaggingClassifier:
        """
        Create a bagging ensemble classifier
        
        Args:
            base_model: Base model to use for bagging
            n_estimators: Number of base estimators
        
        Returns:
            BaggingClassifier instance
        """
        ensemble = BaggingClassifier(base_estimator=base_model, 
                                    n_estimators=n_estimators,
                                    random_state=42)
        return ensemble
    
    def train_ensemble(self, ensemble, X_train: np.ndarray, y_train: np.ndarray):
        """Train an ensemble model"""
        ensemble.fit(X_train, y_train)
        return ensemble
    
    def evaluate_ensemble(self, ensemble, X_test: np.ndarray, y_test: np.ndarray) -> dict:
        """Evaluate an ensemble model and return metrics"""
        y_pred = ensemble.predict(X_test)
        
        metrics = {
            "accuracy": accuracy_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred, average="weighted", zero_division=0),
            "recall": recall_score(y_test, y_pred, average="weighted", zero_division=0),
            "f1_score": f1_score(y_test, y_pred, average="weighted", zero_division=0),
        }
        
        return metrics
    
    def save_ensemble(self, ensemble, name: str):
        """Save an ensemble model to file"""
        model_path = self.models_path / f"{name}.pkl"
        joblib.dump(ensemble, model_path)
    
    def load_ensemble(self, name: str):
        """Load an ensemble model from file"""
        model_path = self.models_path / f"{name}.pkl"
        return joblib.load(model_path)


def create_default_ensemble(config_path: str = "config/params.yaml") -> dict:
    """
    Create a default set of base models for ensembling
    
    Args:
        config_path: Path to configuration file
    
    Returns:
        Dictionary of base models
    """
    import yaml
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    
    base_models = {
        "random_forest": RandomForestClassifier(**config["models"]["random_forest"]),
        "decision_tree": DecisionTreeClassifier(**config["models"]["decision_tree"]),
        "knn": KNeighborsClassifier(**config["models"]["knn"]),
    }
    
    return base_models
