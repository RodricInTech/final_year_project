"""
Metrics Module for ACDS
"""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    precision_recall_curve,
    roc_curve,
    auc,
)
from typing import Dict, List, Tuple, Optional
import matplotlib.pyplot as plt
import seaborn as sns


class MetricsCalculator:
    """Comprehensive metrics calculation for model evaluation"""
    
    @staticmethod
    def calculate_basic_metrics(y_true: np.ndarray, y_pred: np.ndarray, 
                                average: str = "weighted") -> Dict[str, float]:
        """
        Calculate basic classification metrics
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            average: Averaging method for multi-class
        
        Returns:
            Dictionary of metrics
        """
        return {
            "accuracy": accuracy_score(y_true, y_pred),
            "precision": precision_score(y_true, y_pred, average=average, zero_division=0),
            "recall": recall_score(y_true, y_pred, average=average, zero_division=0),
            "f1_score": f1_score(y_true, y_pred, average=average, zero_division=0),
        }
    
    @staticmethod
    def calculate_confusion_matrix(y_true: np.ndarray, y_pred: np.ndarray) -> np.ndarray:
        """
        Calculate confusion matrix
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
        
        Returns:
            Confusion matrix array
        """
        return confusion_matrix(y_true, y_pred)
    
    @staticmethod
    def calculate_roc_metrics(y_true: np.ndarray, y_proba: np.ndarray) -> Dict[str, float]:
        """
        Calculate ROC curve metrics
        
        Args:
            y_true: True labels
            y_proba: Prediction probabilities
        
        Returns:
            Dictionary with ROC metrics
        """
        fpr, tpr, thresholds = roc_curve(y_true, y_proba)
        roc_auc = auc(fpr, tpr)
        
        return {
            "fpr": fpr,
            "tpr": tpr,
            "thresholds": thresholds,
            "auc": roc_auc
        }
    
    @staticmethod
    def calculate_precision_recall(y_true: np.ndarray, y_proba: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Calculate precision-recall curve metrics
        
        Args:
            y_true: True labels
            y_proba: Prediction probabilities
        
        Returns:
            Dictionary with precision-recall metrics
        """
        precision, recall, thresholds = precision_recall_curve(y_true, y_proba)
        pr_auc = auc(recall, precision)
        
        return {
            "precision": precision,
            "recall": recall,
            "thresholds": thresholds,
            "pr_auc": pr_auc
        }
    
    @staticmethod
    def calculate_detection_rate(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate attack detection rate
        
        Args:
            y_true: True labels (1 = attack, 0 = normal)
            y_pred: Predicted labels
        
        Returns:
            Detection rate (true positive rate for attacks)
        """
        if len(y_true) == 0:
            return 0.0
        
        attack_indices = np.where(y_true == 1)[0]
        if len(attack_indices) == 0:
            return 0.0
        
        detected_attacks = np.sum(y_pred[attack_indices] == 1)
        return detected_attacks / len(attack_indices)
    
    @staticmethod
    def calculate_false_positive_rate(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate false positive rate
        
        Args:
            y_true: True labels (1 = attack, 0 = normal)
            y_pred: Predicted labels
        
        Returns:
            False positive rate
        """
        if len(y_true) == 0:
            return 0.0
        
        normal_indices = np.where(y_true == 0)[0]
        if len(normal_indices) == 0:
            return 0.0
        
        false_positives = np.sum(y_pred[normal_indices] == 1)
        return false_positives / len(normal_indices)
    
    @staticmethod
    def calculate_adaptive_metrics(predictions: List[Dict]) -> Dict[str, float]:
        """
        Calculate metrics for adaptive detection system
        
        Args:
            predictions: List of prediction dictionaries with 'prediction', 'true_label', 'confidence'
        
        Returns:
            Dictionary with adaptive metrics
        """
        y_true = np.array([p["true_label"] for p in predictions])
        y_pred = np.array([p["prediction"] for p in predictions])
        confidences = np.array([p["confidence"] for p in predictions])
        
        basic_metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        detection_rate = MetricsCalculator.calculate_detection_rate(y_true, y_pred)
        fpr = MetricsCalculator.calculate_false_positive_rate(y_true, y_pred)
        
        return {
            **basic_metrics,
            "detection_rate": detection_rate,
            "false_positive_rate": fpr,
            "average_confidence": np.mean(confidences),
            "confidence_std": np.std(confidences),
        }


def plot_metrics_comparison(metrics_dict: Dict[str, Dict[str, float]], 
                           save_path: str = None):
    """
    Plot comparison of metrics across multiple models
    
    Args:
        metrics_dict: Dictionary of model_name -> metrics_dict
        save_path: Path to save the plot
    """
    metrics_df = pd.DataFrame(metrics_dict).T
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    metrics_to_plot = ["accuracy", "precision", "recall", "f1_score"]
    
    for idx, metric in enumerate(metrics_to_plot):
        ax = axes[idx // 2, idx % 2]
        if metric in metrics_df.columns:
            metrics_df[metric].plot(kind='bar', ax=ax)
            ax.set_title(metric.capitalize())
            ax.set_ylabel('Score')
            ax.set_ylim([0, 1])
            ax.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()


def calculate_threshold_metrics(y_true: np.ndarray, y_proba: np.ndarray, 
                                thresholds: np.ndarray = None) -> pd.DataFrame:
    """
    Calculate metrics at different threshold levels
    
    Args:
        y_true: True labels
        y_proba: Prediction probabilities
        thresholds: Array of threshold values to test
    
    Returns:
        DataFrame with metrics at each threshold
    """
    if thresholds is None:
        thresholds = np.arange(0.1, 1.0, 0.1)
    
    results = []
    for threshold in thresholds:
        y_pred = (y_proba >= threshold).astype(int)
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        metrics["threshold"] = threshold
        
        results.append(metrics)
    
    return pd.DataFrame(results)
