import numpy as np
import pandas as pd
import yaml
import joblib
from pathlib import Path
from typing import Optional, Dict, List, Tuple
from sklearn.metrics import (
    f1_score,
    precision_score,
    recall_score,
    accuracy_score,
    confusion_matrix,
    classification_report,
)
from sklearn.base import BaseEstimator
import logging
import matplotlib.pyplot as plt
import seaborn as sns

# --- Load Configuration ---
with open("../../config/params.yaml", "r") as f:
    config = yaml.safe_load(f)

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("../../results/logs/adaptive_component.log"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

# --- Paths ---
MODELS_PATH = Path(config["paths"]["models"])
RESULTS_PATH = Path(config["paths"]["results"]) / "reports"
PLOTS_PATH = Path(config["paths"]["plots"])
MODELS_PATH.mkdir(parents=True, exist_ok=True)
RESULTS_PATH.mkdir(parents=True, exist_ok=True)
PLOTS_PATH.mkdir(parents=True, exist_ok=True)



class AdaptiveThreshold:
    """
    A dynamic thresholding mechanism that adjusts detection thresholds
    based on recent performance metrics (e.g., F1-score, precision, recall).
    Uses Exponentially Weighted Moving Average (EWMA) for smooth updates.

    Attributes:
        initial_threshold (float): Starting threshold for detection.
        alpha (float): Smoothing factor for EWMA (0 < alpha < 1).
        window_size (int): Number of recent metrics to consider.
        metric (str): Performance metric to optimize ('f1', 'precision', 'recall').
        history (List[float]): Stores recent metric values.
        thresholds (List[float]): Stores historical threshold values.
    """

    def __init__(
        self,
        initial_threshold: float = 0.5,
        alpha: float = 0.1,
        window_size: int = 100,
        metric: str = "f1",
    ):
        self.initial_threshold = initial_threshold
        self.alpha = alpha
        self.window_size = window_size
        self.metric = metric
        self.history: List[float] = []
        self.thresholds: List[float] = [initial_threshold]
        self.threshold = initial_threshold

        # Validate inputs
        if not 0 < alpha < 1:
            raise ValueError("Alpha must be between 0 and 1.")
        if window_size <= 0:
            raise ValueError("Window size must be positive.")
        if metric not in ["f1", "precision", "recall", "accuracy"]:
            raise ValueError("Metric must be 'f1', 'precision', 'recall', or 'accuracy'.")

        logger.info(
            f"Initialized AdaptiveThreshold: initial_threshold={initial_threshold}, "
            f"alpha={alpha}, window_size={window_size}, metric={metric}"
        )

    def update_threshold(self, new_metric: float) -> None:
        """
        Update the detection threshold using EWMA based on the new metric value.

        Args:
            new_metric (float): New performance metric value (e.g., F1-score).
        """
        # Add new metric to history
        self.history.append(new_metric)
        if len(self.history) > self.window_size:
            self.history.pop(0)  # Maintain window size

        # Calculate EWMA of the history
        if len(self.history) > 0:
            ewma = np.mean(self.history)  # Simple average (replace with true EWMA if needed)
            # Update threshold: move toward the EWMA of the metric
            self.threshold = self.alpha * ewma + (1 - self.alpha) * self.threshold
            self.thresholds.append(self.threshold)

        logger.info(
            f"Updated threshold: {self.threshold:.4f} | "
            f"Metric ({self.metric}): {new_metric:.4f} | "
            f"History length: {len(self.history)}"
        )

    def get_threshold(self) -> float:
        """Return the current detection threshold."""
        return self.threshold

    def reset(self) -> None:
        """Reset the threshold and history to initial state."""
        self.threshold = self.initial_threshold
        self.history = []
        self.thresholds = [self.initial_threshold]
        logger.info("AdaptiveThreshold reset to initial state.")

    def plot_threshold_history(self, save_path: Optional[str] = None) -> None:
        """Plot the history of threshold adjustments."""
        plt.figure(figsize=(12, 6))
        plt.plot(self.thresholds, label="Adaptive Threshold", color="blue")
        plt.axhline(
            y=self.initial_threshold,
            color="red",
            linestyle="--",
            label="Initial Threshold",
        )
        plt.xlabel("Update Step", fontsize=12)
        plt.ylabel("Threshold Value", fontsize=12)
        plt.title("Adaptive Threshold History", fontsize=14)
        plt.legend()
        plt.grid(True, alpha=0.3)

        if save_path:
            plt.savefig(save_path, dpi=200, bbox_inches="tight")
            logger.info(f"Threshold history plot saved to {save_path}")
        plt.show()



class AdaptiveCyberDefenseSystem:
    """
    A lightweight adaptive cyber defense system that combines:
    - A base machine learning model (e.g., Random Forest, Isolation Forest).
    - An adaptive thresholding mechanism for dynamic detection.

    Attributes:
        model: The base ML model for anomaly/attack detection.
        adaptive_threshold (AdaptiveThreshold): Dynamic thresholding component.
        metric (str): Performance metric to optimize.
    """

    def __init__(
        self,
        model: BaseEstimator,
        adaptive_threshold: Optional[AdaptiveThreshold] = None,
        metric: str = "f1",
    ):
        self.model = model
        self.metric = metric
        self.adaptive_threshold = (
            adaptive_threshold
            if adaptive_threshold
            else AdaptiveThreshold(metric=metric)
        )
        logger.info("Initialized AdaptiveCyberDefenseSystem.")

    def predict_adaptive(
        self,
        X: pd.DataFrame,
        y_true: Optional[pd.Series] = None,
        batch_size: int = 100,
        update_threshold: bool = True,
    ) -> Tuple[np.ndarray, List[float], List[float]]:
        """
        Predict using the base model and adaptive threshold.
        Optionally updates the threshold based on performance metrics.

        Args:
            X (pd.DataFrame): Input features for prediction.
            y_true (pd.Series, optional): True labels for metric calculation.
            batch_size (int): Number of samples per batch for adaptive updates.
            update_threshold (bool): Whether to update the threshold dynamically.

        Returns:
            Tuple[np.ndarray, List[float], List[float]]:
                - Predictions (0 or 1).
                - List of F1-scores (or other metrics) per batch.
                - List of threshold values per batch.
        """
        if y_true is None and update_threshold:
            raise ValueError("y_true must be provided if update_threshold=True.")

        predictions = []
        metrics_history = []
        thresholds_history = []

        for i in range(0, len(X), batch_size):
            X_batch = X.iloc[i : i + batch_size]
            y_batch = y_true.iloc[i : i + batch_size] if y_true is not None else None

            # Predict probabilities for class 1 (anomaly/attack)
            y_proba = self.model.predict_proba(X_batch)[:, 1]
            current_threshold = self.adaptive_threshold.get_threshold()
            y_pred_batch = (y_proba >= current_threshold).astype(int)

            predictions.extend(y_pred_batch)

            if update_threshold and y_batch is not None:
                # Calculate metric for the batch
                if self.metric == "f1":
                    metric_value = f1_score(y_batch, y_pred_batch)
                elif self.metric == "precision":
                    metric_value = precision_score(y_batch, y_pred_batch)
                elif self.metric == "recall":
                    metric_value = recall_score(y_batch, y_pred_batch)
                elif self.metric == "accuracy":
                    metric_value = accuracy_score(y_batch, y_pred_batch)
                else:
                    raise ValueError(f"Unknown metric: {self.metric}")

                metrics_history.append(metric_value)
                self.adaptive_threshold.update_threshold(metric_value)
                thresholds_history.append(self.adaptive_threshold.get_threshold())

        return np.array(predictions), metrics_history, thresholds_history

    def evaluate(
        self,
        X_test: pd.DataFrame,
        y_test: pd.Series,
        batch_size: int = 100,
    ) -> Dict:
        """
        Evaluate the adaptive system on test data.

        Args:
            X_test (pd.DataFrame): Test features.
            y_test (pd.Series): Test labels.
            batch_size (int): Batch size for adaptive updates.

        Returns:
            Dict: Evaluation metrics and history.
        """
        y_pred, metrics_history, thresholds_history = self.predict_adaptive(
            X_test, y_test, batch_size=batch_size, update_threshold=True
        )

        # Calculate overall metrics
        evaluation = {
            "f1": f1_score(y_test, y_pred),
            "precision": precision_score(y_test, y_pred),
            "recall": recall_score(y_test, y_pred),
            "accuracy": accuracy_score(y_test, y_pred),
            "confusion_matrix": confusion_matrix(y_test, y_pred),
            "classification_report": classification_report(y_test, y_pred),
            "metrics_history": metrics_history,
            "thresholds_history": thresholds_history,
        }

        logger.info(
            f"Evaluation - F1: {evaluation['f1']:.4f}, "
            f"Precision: {evaluation['precision']:.4f}, "
            f"Recall: {evaluation['recall']:.4f}, "
            f"Accuracy: {evaluation['accuracy']:.4f}"
        )

        return evaluation

    def save_results(
        self,
        evaluation: Dict,
        dataset_name: str,
        model_name: str,
    ) -> None:
        """
        Save evaluation results to files.

        Args:
            evaluation (Dict): Results from `evaluate()`.
            dataset_name (str): Name of the dataset (e.g., "NSL-KDD").
            model_name (str): Name of the base model (e.g., "random_forest").
        """
        # Save metrics to a text file
        metrics_path = RESULTS_PATH / f"{model_name}_{dataset_name}_metrics.txt"
        with open(metrics_path, "w") as f:
            f.write(f"=== Evaluation Metrics for {model_name} on {dataset_name} ===\n")
            f.write(f"F1-Score: {evaluation['f1']:.4f}\n")
            f.write(f"Precision: {evaluation['precision']:.4f}\n")
            f.write(f"Recall: {evaluation['recall']:.4f}\n")
            f.write(f"Accuracy: {evaluation['accuracy']:.4f}\n")
            f.write("\nConfusion Matrix:\n")
            f.write(str(evaluation["confusion_matrix"]) + "\n")
            f.write("\nClassification Report:\n")
            f.write(evaluation["classification_report"])

        # Save threshold history plot
        plot_path = PLOTS_PATH / f"{model_name}_{dataset_name}_threshold_history.png"
        self.adaptive_threshold.plot_threshold_history(save_path=plot_path)

        # Save metrics history plot
        plt.figure(figsize=(12, 6))
        plt.plot(evaluation["metrics_history"], label=self.metric, color="green")
        plt.xlabel("Batch", fontsize=12)
        plt.ylabel(self.metric, fontsize=12)
        plt.title(f"{self.metric.capitalize()} History Over Batches", fontsize=14)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(PLOTS_PATH / f"{model_name}_{dataset_name}_{self.metric}_history.png", dpi=200, bbox_inches="tight")
        plt.show()

        logger.info(f"Results saved to {metrics_path} and {plot_path}")

---

def simulate_attack_scenario(
    acds: AdaptiveCyberDefenseSystem,
    df: pd.DataFrame,
    attack_type: str,
    target_col: str = "label",
    batch_size: int = 100,
) -> Dict:
    """
    Simulate an attack scenario and evaluate the adaptive system.

    Args:
        acds (AdaptiveCyberDefenseSystem): The adaptive defense system.
        df (pd.DataFrame): Dataset containing the attack scenario.
        attack_type (str): Type of attack to simulate (e.g., "DoS", "Probe").
        target_col (str): Name of the target column.
        batch_size (int): Batch size for adaptive updates.

    Returns:
        Dict: Evaluation results for the scenario.
    """
    # Filter dataset for the attack type and normal traffic
    attack_df = df[df[target_col] == attack_type]
    normal_df = df[df[target_col] == "Normal"].sample(n=len(attack_df), random_state=42)

    # Combine and shuffle
    scenario_df = pd.concat([attack_df, normal_df]).sample(frac=1, random_state=42)
    X_scenario = scenario_df.drop(columns=[target_col])
    y_scenario = scenario_df[target_col].apply(lambda x: 1 if x != "Normal" else 0)  # Binary labels

    # Evaluate
    evaluation = acds.evaluate(X_scenario, y_scenario, batch_size=batch_size)
    evaluation["attack_type"] = attack_type
    evaluation["n_samples"] = len(X_scenario)

    logger.info(
        f"Simulated {attack_type} attack: "
        f"F1={evaluation['f1']:.4f}, "
        f"Samples={evaluation['n_samples']}"
    )

    return evaluation



if __name__ == "__main__":
    # Example usage
    import joblib
    from sklearn.ensemble import RandomForestClassifier

    # --- Load a pre-trained model ---
    model_path = MODELS_PATH / "random_forest_NSL-KDD.pkl"
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found at {model_path}. Train a model first!")
    model = joblib.load(model_path)

    # --- Load preprocessed test data ---
    test_data_path = Path("../../data/processed/NSL-KDD_processed.csv")
    if not test_data_path.exists():
        raise FileNotFoundError(f"Test data not found at {test_data_path}. Preprocess data first!")
    test_data = pd.read_csv(test_data_path)

    # Separate features and labels
    X_test = test_data.drop(columns=["label"])  # Replace "label" with your target column
    y_test = test_data["label"].apply(lambda x: 1 if x != "Normal" else 0)  # Binary labels

    # --- Initialize Adaptive System ---
    acds = AdaptiveCyberDefenseSystem(
        model=model,
        adaptive_threshold=AdaptiveThreshold(
            initial_threshold=0.5,
            alpha=0.1,
            window_size=50,
            metric="f1",
        ),
    )

    # --- Evaluate on test data ---
    evaluation = acds.evaluate(X_test, y_test, batch_size=100)
    acds.save_results(evaluation, dataset_name="NSL-KDD", model_name="random_forest")

    # --- Simulate attack scenarios ---
    attack_types = ["DoS", "Probe", "U2R", "R2L"]  # Replace with your attack types
    for attack in attack_types:
        try:
            scenario_results = simulate_attack_scenario(
                acds, test_data, attack_type=attack, target_col="label", batch_size=100
            )
            acds.save_results(
                scenario_results,
                dataset_name="NSL-KDD",
                model_name=f"random_forest_{attack}",
            )
        except Exception as e:
            logger.error(f"Error simulating {attack}: {e}")