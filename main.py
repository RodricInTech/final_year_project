#!/usr/bin/env python3
"""
Main execution script for Adaptive Cyber Defense System
"""

import sys
import argparse
import logging
from pathlib import Path
import yaml
import pandas as pd
import numpy as np
from datetime import datetime

# Add src to path
sys.path.append(str(Path(__file__).parent))
from src.preprocessing.data_preprocessor import DataPreprocessor
from src.models.detection_models import DetectionModels
from src.models.adaptive_component import AdaptiveDetector, EnsembleAdaptiveDetector
from src.simulation.attack_simulator import AttackSimulator
from src.response.response_handler import ResponseHandler, AutomatedResponseSystem
from src.utils.logger import setup_logging
from src.utils.visualization import Visualizer


def load_config(config_path: str = "config/params.yaml"):
    """Load configuration from YAML file"""
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config


def main(args):
    """Main execution function"""

    # Setup logging
    setup_logging("logs/acds.log")
    logger = logging.getLogger(__name__)

    logger.info("=" * 60)
    logger.info("ADAPTIVE CYBER DEFENSE SYSTEM - STARTING")
    logger.info("=" * 60)

    # Load configuration
    config = load_config()

    # Initialize components
    preprocessor = DataPreprocessor()
    detector = DetectionModels()
    simulator = AttackSimulator()
    visualizer = Visualizer()

    # Choose execution mode
    if args.mode == "train":
        logger.info("MODE: Training")
        run_training(args, config, preprocessor, detector, visualizer)

    elif args.mode == "test":
        logger.info("MODE: Testing")
        run_testing(args, config, preprocessor, detector, simulator, visualizer)

    elif args.mode == "simulate":
        logger.info("MODE: Simulation")
        run_simulation(args, config, preprocessor, detector, simulator, visualizer)

    elif args.mode == "all":
        logger.info("MODE: Full Pipeline")
        run_full_pipeline(args, config, preprocessor, detector, simulator, visualizer)

    else:
        logger.error(f"Unknown mode: {args.mode}")
        sys.exit(1)

    logger.info("=" * 60)
    logger.info("ADAPTIVE CYBER DEFENSE SYSTEM - COMPLETED")
    logger.info("=" * 60)


def run_training(args, config, preprocessor, detector, visualizer):
    """Run training phase"""
    logger.info("Starting training phase...")

    # Load and preprocess data
    data = preprocessor.preprocess(
        train_path=config["data"]["train_path"],
        test_path=config["data"]["test_path"],
        feature_selection=config["preprocessing"]["feature_selection"],
        n_features=config["preprocessing"]["n_features"],
    )

    # Initialize models
    detector.initialize_models()

    # Train all models
    summary = detector.train_all_models(
        data["X_train"].values,
        data["y_train"].values,
        data["X_test"].values,
        data["y_test"].values,
    )

    # Save results
    summary.to_csv("results/reports/model_comparison.csv", index=False)
    logger.info(f"Model comparison saved to results/reports/model_comparison.csv")

    # Visualize results
    visualizer.plot_model_comparison(summary, "results/plots/model_comparison.png")
    visualizer.plot_confusion_matrices(
        detector.results, "results/plots/confusion_matrices.png"
    )

    logger.info("Training phase completed!")


def run_testing(args, config, preprocessor, detector, simulator, visualizer):
    """Run testing phase"""
    logger.info("Starting testing phase...")

    # Load data
    data = preprocessor.preprocess(
        train_path=config["data"]["train_path"],
        test_path=config["data"]["test_path"],
        feature_selection=config["preprocessing"]["feature_selection"],
        n_features=config["preprocessing"]["n_features"],
    )

    # Initialize models
    detector.initialize_models()

    # Train and test
    summary = detector.train_all_models(
        data["X_train"].values,
        data["y_train"].values,
        data["X_test"].values,
        data["y_test"].values,
    )

    # Create test scenarios
    test_scenarios = [
        ("DoS", 200, 0.7),
        ("Probe", 150, 0.6),
        ("R2L", 100, 0.8),
        ("U2R", 50, 0.9),
    ]

    # Test each scenario
    for attack_type, n_samples, intensity in test_scenarios:
        logger.info(f"Testing {attack_type} attack...")

        # Generate attack data
        if attack_type == "DoS":
            X_attack = simulator.generate_dos_attack(n_samples, intensity)
        elif attack_type == "Probe":
            X_attack = simulator.generate_probe_attack(n_samples, intensity)
        elif attack_type == "R2L":
            X_attack = simulator.generate_r2l_attack(n_samples, intensity)
        elif attack_type == "U2R":
            X_attack = simulator.generate_u2r_attack(n_samples, intensity)
        else:
            continue

        # Test model
        model = detector.models[detector.best_model_name]
        y_pred = model.predict(X_attack)

        # Log results
        detection_rate = sum(y_pred) / n_samples
        logger.info(f"{attack_type} detection rate: {detection_rate:.2%}")

    logger.info("Testing phase completed!")


def run_simulation(args, config, preprocessor, detector, simulator, visualizer):
    """Run simulation phase"""
    logger.info("Starting simulation phase...")

    # Setup
    response_handler = ResponseHandler("results/logs/response_logs.json")
    auto_response = AutomatedResponseSystem(response_handler)

    # Load data
    data = preprocessor.preprocess(
        train_path=config["data"]["train_path"],
        test_path=config["data"]["test_path"],
        feature_selection=config["preprocessing"]["feature_selection"],
        n_features=config["preprocessing"]["n_features"],
    )

    # Train model
    detector.initialize_models()
    detector.train_all_models(
        data["X_train"].values,
        data["y_train"].values,
        data["X_test"].values,
        data["y_test"].values,
    )

    # Get best model
    best_model = detector.models[detector.best_model_name]

    # Create adaptive detector
    adaptive = AdaptiveDetector(
        base_model=best_model,
        window_size=config["adaptive"]["window_size"],
        adaptation_rate=config["adaptive"]["adaptation_rate"],
    )

    # Create streaming data
    X_stream, y_stream = simulator.create_streaming_scenario(
        total_samples=config["simulation"]["total_samples"],
        attack_probability=config["simulation"]["attack_probability"],
        concept_drift=config["simulation"]["concept_drift"],
    )

    # Run simulation
    logger.info("Running simulation...")
    results = []

    for i in range(len(X_stream)):
        X_sample = X_stream[i : i + 1]
        true_label = y_stream[i]

        # Get prediction
        pred, conf = adaptive.predict(X_sample, true_label)

        # Generate alert if attack detected
        if pred == 1:
            alert_data = {
                "ip_address": f"192.168.1.{i % 256}",
                "threat_score": conf,
                "detection_type": "anomaly" if true_label == 1 else "false_positive",
                "description": f"Threat detected at step {i}",
            }
            response = auto_response.handle_alert(alert_data)
        else:
            response = None

        results.append(
            {
                "step": i,
                "prediction": pred,
                "true_label": true_label,
                "confidence": conf,
                "threshold": adaptive.threshold,
                "response": response,
            }
        )

        if i % 100 == 0:
            logger.info(
                f"Step {i}: Threshold={adaptive.threshold:.3f}, "
                f"Drift={adaptive.is_drift_detected}"
            )

    # Save results
    results_df = pd.DataFrame(results)
    results_df.to_csv("results/reports/simulation_results.csv", index=False)
    logger.info("Simulation results saved to results/reports/simulation_results.csv")

    # Visualize results
    visualizer.plot_simulation_results(
        results_df, "results/plots/simulation_results.png"
    )

    # Show statistics
    summary = adaptive.get_performance_summary()
    logger.info("\nAdaptive Detector Summary:")
    for key, value in summary.items():
        logger.info(f"  {key}: {value}")

    # Show response statistics
    stats = response_handler.get_alert_statistics()
    logger.info("\nResponse System Statistics:")
    for key, value in stats.items():
        logger.info(f"  {key}: {value}")

    logger.info("Simulation phase completed!")


def run_full_pipeline(args, config, preprocessor, detector, simulator, visualizer):
    """Run the complete pipeline"""
    logger.info("Starting full pipeline...")

    # Run all phases
    run_training(args, config, preprocessor, detector, visualizer)
    run_testing(args, config, preprocessor, detector, simulator, visualizer)
    run_simulation(args, config, preprocessor, detector, simulator, visualizer)

    logger.info("Full pipeline completed!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Adaptive Cyber Defense System")
    parser.add_argument(
        "--mode",
        type=str,
        default="all",
        choices=["train", "test", "simulate", "all"],
        help="Execution mode",
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config/params.yaml",
        help="Configuration file path",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")

    args = parser.parse_args()
    main(args)
