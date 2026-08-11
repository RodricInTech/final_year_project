"""
Performance Testing Module for ACDS
"""

import pandas as pd
import numpy as np
import time
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)
from typing import Dict, List, Tuple
import matplotlib.pyplot as plt
import seaborn as sns


class PerformanceTester:
    """Performance testing and evaluation class"""
    
    def __init__(self):
        """Initialize the performance tester"""
        self.results = []
        self.timing_results = {}
    
    def evaluate_model_performance(self, model, X_test: np.ndarray, y_test: np.ndarray,
                                  model_name: str = "model") -> dict:
        """
        Evaluate model performance with comprehensive metrics
        
        Args:
            model: Trained model to evaluate
            X_test: Test features
            y_test: Test labels
            model_name: Name of the model for identification
        
        Returns:
            Dictionary of performance metrics
        """
        start_time = time.time()
        y_pred = model.predict(X_test)
        inference_time = time.time() - start_time
        
        # Get prediction probabilities if available
        try:
            y_proba = model.predict_proba(X_test)[:, 1]
            auc_score = roc_auc_score(y_test, y_proba)
        except:
            y_proba = None
            auc_score = None
        
        metrics = {
            "model_name": model_name,
            "accuracy": accuracy_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred, average="weighted", zero_division=0),
            "recall": recall_score(y_test, y_pred, average="weighted", zero_division=0),
            "f1_score": f1_score(y_test, y_pred, average="weighted", zero_division=0),
            "auc_score": auc_score,
            "inference_time": inference_time,
            "confusion_matrix": confusion_matrix(y_test, y_pred),
            "classification_report": classification_report(y_test, y_pred),
        }
        
        self.results.append(metrics)
        return metrics
    
    def measure_training_time(self, model, X_train: np.ndarray, y_train: np.ndarray,
                             model_name: str = "model") -> float:
        """
        Measure model training time
        
        Args:
            model: Model to train
            X_train: Training features
            y_train: Training labels
            model_name: Name of the model
        
        Returns:
            Training time in seconds
        """
        start_time = time.time()
        model.fit(X_train, y_train)
        training_time = time.time() - start_time
        
        self.timing_results[model_name] = {
            "training_time": training_time,
            "samples": len(X_train),
            "features": X_train.shape[1]
        }
        
        return training_time
    
    def compare_models(self, models_dict: Dict[str, object], 
                      X_test: np.ndarray, y_test: np.ndarray) -> pd.DataFrame:
        """
        Compare multiple models and return summary DataFrame
        
        Args:
            models_dict: Dictionary of model_name -> model_instance
            X_test: Test features
            y_test: Test labels
        
        Returns:
            DataFrame with comparison results
        """
        comparison_data = []
        
        for model_name, model in models_dict.items():
            metrics = self.evaluate_model_performance(model, X_test, y_test, model_name)
            comparison_data.append({
                "model": model_name,
                "accuracy": metrics["accuracy"],
                "precision": metrics["precision"],
                "recall": metrics["recall"],
                "f1_score": metrics["f1_score"],
                "auc_score": metrics["auc_score"],
                "inference_time": metrics["inference_time"],
            })
        
        return pd.DataFrame(comparison_data)
    
    def plot_confusion_matrix(self, cm: np.ndarray, class_names: List[str] = None,
                             title: str = "Confusion Matrix", save_path: str = None):
        """
        Plot confusion matrix
        
        Args:
            cm: Confusion matrix array
            class_names: List of class names
            title: Plot title
            save_path: Path to save the plot
        """
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                   xticklabels=class_names, yticklabels=class_names)
        plt.title(title)
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()
    
    def generate_performance_report(self, save_path: str = None) -> pd.DataFrame:
        """
        Generate a comprehensive performance report
        
        Args:
            save_path: Path to save the report CSV
        
        Returns:
            DataFrame with all results
        """
        if not self.results:
            raise ValueError("No evaluation results available. Run evaluate_model_performance first.")
        
        report_data = []
        for result in self.results:
            report_data.append({
                "model": result["model_name"],
                "accuracy": result["accuracy"],
                "precision": result["precision"],
                "recall": result["recall"],
                "f1_score": result["f1_score"],
                "auc_score": result["auc_score"],
                "inference_time_ms": result["inference_time"] * 1000,
            })
        
        report_df = pd.DataFrame(report_data)
        
        if save_path:
            report_df.to_csv(save_path, index=False)
        
        return report_df
    
    def get_best_model(self, metric: str = "f1_score") -> dict:
        """
        Get the best performing model based on a metric
        
        Args:
            metric: Metric to use for comparison
        
        Returns:
            Dictionary with best model information
        """
        if not self.results:
            raise ValueError("No evaluation results available")
        
        best_result = max(self.results, key=lambda x: x[metric] if x[metric] is not None else 0)
        return best_result
