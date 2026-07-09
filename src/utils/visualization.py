"""
Visualization utilities for Adaptive Cyber Defense System
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
import logging
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Visualizer:
    """Visualization utilities for ACDS"""

    def __init__(self, style: str = "seaborn-v0_8-darkgrid"):
        """Initialize visualizer with style"""
        plt.style.use(style)
        sns.set_palette("husl")
        self.figures_dir = Path("results/plots")
        self.figures_dir.mkdir(parents=True, exist_ok=True)

    def plot_model_comparison(self, df: pd.DataFrame, save_path: Optional[str] = None):
        """Plot model comparison bar chart"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))

        # Plot accuracy, precision, recall, f1
        metrics = ["Accuracy", "Precision", "Recall", "F1-Score"]
        df_melted = df.melt(id_vars=["Model"], value_vars=metrics)

        sns.barplot(
            data=df_melted,
            x="Model",
            y="value",
            hue="variable",
            ax=axes[0],
            palette="Set2",
        )
        axes[0].set_title("Model Performance Comparison")
        axes[0].set_xlabel("Model")
        axes[0].set_ylabel("Score")
        axes[0].legend(title="Metric", bbox_to_anchor=(1.05, 1))
        axes[0].set_ylim(0, 1)

        # Plot F1 scores with training time
        ax2 = axes[1]
        ax2.bar(
            df["Model"], df["F1-Score"], color="skyblue", alpha=0.7, label="F1 Score"
        )
        ax2.set_title("F1 Score vs Training Time")
        ax2.set_xlabel("Model")
        ax2.set_ylabel("F1 Score")
        ax2.set_ylim(0, 1)

        # Add training time as text
        if "Training_Time" in df.columns:
            for i, row in df.iterrows():
                ax2.text(
                    i,
                    row["F1-Score"] + 0.02,
                    f"{row['Training_Time']:.1f}s",
                    ha="center",
                    va="bottom",
                    fontsize=9,
                )

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Model comparison plot saved to {save_path}")
        plt.show()

    def plot_confusion_matrices(self, results: Dict, save_path: Optional[str] = None):
        """Plot confusion matrices for all models"""
        n_models = len(results)
        if n_models == 0:
            logger.warning("No results to plot")
            return

        cols = min(3, n_models)
        rows = (n_models + cols - 1) // cols

        fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 4 * rows))
        axes = axes.flatten() if isinstance(axes, np.ndarray) else [axes]

        for idx, (model_name, metrics) in enumerate(results.items()):
            if idx >= len(axes):
                break

            cm = metrics.get("confusion_matrix")
            if cm is None:
                continue

            sns.heatmap(
                cm,
                annot=True,
                fmt="d",
                cmap="Blues",
                xticklabels=["Normal", "Attack"],
                yticklabels=["Normal", "Attack"],
                ax=axes[idx],
            )
            axes[idx].set_title(f'{model_name}\nAccuracy: {metrics["accuracy"]:.3f}')
            axes[idx].set_xlabel("Predicted")
            axes[idx].set_ylabel("True")

        # Hide empty subplots
        for idx in range(len(results), len(axes)):
            axes[idx].set_visible(False)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Confusion matrices saved to {save_path}")
        plt.show()

    def plot_simulation_results(
        self, df: pd.DataFrame, save_path: Optional[str] = None
    ):
        """Plot simulation results over time"""
        fig, axes = plt.subplots(3, 1, figsize=(14, 10))

        # Plot 1: Predictions vs True Labels
        axes[0].plot(df["step"], df["true_label"], "g-", label="True Label", alpha=0.5)
        axes[0].plot(df["step"], df["prediction"], "r-", label="Prediction", alpha=0.5)
        axes[0].set_title("Model Predictions vs True Labels")
        axes[0].set_xlabel("Step")
        axes[0].set_ylabel("Label")
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)

        # Plot 2: Confidence and Threshold
        axes[1].plot(df["step"], df["confidence"], "b-", label="Confidence", alpha=0.6)
        axes[1].plot(df["step"], df["threshold"], "r-", label="Threshold", alpha=0.6)
        axes[1].fill_between(
            df["step"],
            0,
            df["confidence"],
            where=df["prediction"] == 1,
            color="red",
            alpha=0.1,
        )
        axes[1].set_title("Detection Confidence and Dynamic Threshold")
        axes[1].set_xlabel("Step")
        axes[1].set_ylabel("Value")
        axes[1].set_ylim(-0.1, 1.1)
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)

        # Plot 3: Error Rate
        df["error"] = (df["prediction"] != df["true_label"]).astype(int)
        # Calculate rolling error rate
        window = 50
        if len(df) > window:
            df["rolling_error"] = df["error"].rolling(window=window).mean()
            axes[2].plot(
                df["step"], df["rolling_error"], "r-", label="Rolling Error Rate"
            )
        else:
            axes[2].plot(df["step"], df["error"], "ro-", label="Error", markersize=2)

        axes[2].set_title("Error Rate Over Time")
        axes[2].set_xlabel("Step")
        axes[2].set_ylabel("Error Rate")
        axes[2].set_ylim(-0.1, 1.1)
        axes[2].legend()
        axes[2].grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Simulation results plot saved to {save_path}")
        plt.show()

    def plot_attack_distribution(
        self, df: pd.DataFrame, save_path: Optional[str] = None
    ):
        """Plot attack type distribution"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))

        # Attack type distribution
        if "label" in df.columns:
            attack_counts = df["label"].value_counts().head(15)

            axes[0].bar(
                attack_counts.index, attack_counts.values, color="skyblue", alpha=0.7
            )
            axes[0].set_title("Top 15 Attack Types")
            axes[0].set_xlabel("Attack Type")
            axes[0].set_ylabel("Count")
            axes[0].tick_params(axis="x", rotation=45)

        # Binary distribution
        if "label_binary" in df.columns:
            binary_counts = df["label_binary"].value_counts()
            labels = ["Normal", "Attack"]
            colors = ["green", "red"]

            axes[1].pie(
                binary_counts,
                labels=labels,
                autopct="%1.1f%%",
                colors=colors,
                startangle=90,
            )
            axes[1].set_title("Normal vs Attack Distribution")

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Attack distribution plot saved to {save_path}")
        plt.show()

    def plot_feature_importance(
        self, df: pd.DataFrame, save_path: Optional[str] = None
    ):
        """Plot feature importance"""
        fig, ax = plt.subplots(figsize=(10, 8))

        # Sort by importance
        df = df.sort_values("Importance", ascending=True)

        ax.barh(
            df["Feature"].head(20),
            df["Importance"].head(20),
            color="steelblue",
            alpha=0.7,
        )
        ax.set_title("Top 20 Feature Importance")
        ax.set_xlabel("Importance")

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            logger.info(f"Feature importance plot saved to {save_path}")
        plt.show()
