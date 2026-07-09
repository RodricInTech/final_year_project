"""
Attack Simulation Module for Adaptive Cyber Defense System
Simulates various cyber attack scenarios for testing
"""

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
import logging
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
import random

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class AttackScenario:
    """Attack scenario configuration"""

    name: str
    attack_type: str
    severity: float  # 0-1
    duration: int  # Number of samples
    intensity: float  # 0-1
    description: str


class AttackSimulator:
    """Simulates various attack scenarios for testing"""

    def __init__(self, n_features: int = 41, random_state: int = 42):
        self.n_features = n_features
        self.random_state = random_state
        np.random.seed(random_state)
        random.seed(random_state)

        self.attack_scenarios = []

    def create_normal_traffic(self, n_samples: int = 1000) -> np.ndarray:
        """Generate normal traffic patterns"""
        # Use make_classification to create normal-like data
        X, _ = make_classification(
            n_samples=n_samples,
            n_features=self.n_features,
            n_informative=20,
            n_redundant=10,
            n_repeated=5,
            n_clusters_per_class=1,
            random_state=self.random_state,
            flip_y=0.05,  # Some noise
        )

        # Scale to reasonable values
        X = np.abs(X) * 10

        return X

    def generate_dos_attack(self, n_samples: int, intensity: float = 0.5) -> np.ndarray:
        """Generate DoS attack patterns"""
        X = self.create_normal_traffic(n_samples)

        # DoS characteristics: high rates, many connections
        # Modify features to simulate DoS
        X[:, 0] += intensity * 100  # duration
        X[:, 22] += intensity * 200  # count
        X[:, 23] += intensity * 150  # srv_count

        # Add more aggressive patterns
        X[:, 24] += intensity * 0.5  # serror_rate
        X[:, 25] += intensity * 0.5  # srv_serror_rate

        return X

    def generate_probe_attack(
        self, n_samples: int, intensity: float = 0.5
    ) -> np.ndarray:
        """Generate network probe/scan attack patterns"""
        X = self.create_normal_traffic(n_samples)

        # Probe characteristics: many services, different hosts
        X[:, 2] += intensity * 100  # service
        X[:, 26] += intensity * 0.5  # rerror_rate
        X[:, 29] += intensity * 0.5  # diff_srv_rate
        X[:, 30] += intensity * 0.5  # srv_diff_host_rate

        return X

    def generate_r2l_attack(self, n_samples: int, intensity: float = 0.5) -> np.ndarray:
        """Generate Remote to Local (R2L) attack patterns"""
        X = self.create_normal_traffic(n_samples)

        # R2L characteristics: unauthorized access attempts
        X[:, 3] += intensity * 50  # flag
        X[:, 10] += intensity * 20  # num_failed_logins
        X[:, 11] = intensity * 0.8  # logged_in (lower)

        return X

    def generate_u2r_attack(self, n_samples: int, intensity: float = 0.5) -> np.ndarray:
        """Generate User to Root (U2R) attack patterns"""
        X = self.create_normal_traffic(n_samples)

        # U2R characteristics: privilege escalation
        X[:, 12] += intensity * 10  # num_compromised
        X[:, 13] += intensity * 5  # root_shell
        X[:, 15] += intensity * 10  # num_root

        return X

    def generate_web_attack(self, n_samples: int, intensity: float = 0.5) -> np.ndarray:
        """Generate web-based attack patterns (SQL injection, XSS, etc.)"""
        X = self.create_normal_traffic(n_samples)

        # Web attack characteristics: unusual web traffic
        X[:, 2] += intensity * 20  # service (web related)
        X[:, 4] += intensity * 100  # src_bytes
        X[:, 5] += intensity * 50  # dst_bytes

        return X

    def create_attack_scenario(
        self,
        name: str,
        attack_type: str,
        n_samples: int,
        intensity: float = 0.5,
        start_sample: int = 0,
    ) -> Dict:
        """
        Create a specific attack scenario

        Args:
            name: Scenario name
            attack_type: Type of attack (DoS, Probe, R2L, U2R, Web)
            n_samples: Number of attack samples
            intensity: Attack intensity (0-1)
            start_sample: Where to insert in normal traffic

        Returns:
            Dictionary with attack data
        """
        # Generate attack data
        if attack_type == "DoS":
            X = self.generate_dos_attack(n_samples, intensity)
        elif attack_type == "Probe":
            X = self.generate_probe_attack(n_samples, intensity)
        elif attack_type == "R2L":
            X = self.generate_r2l_attack(n_samples, intensity)
        elif attack_type == "U2R":
            X = self.generate_u2r_attack(n_samples, intensity)
        elif attack_type == "Web":
            X = self.generate_web_attack(n_samples, intensity)
        else:
            raise ValueError(f"Unknown attack type: {attack_type}")

        # Create labels (1 for attack)
        y = np.ones(n_samples, dtype=int)

        # Store scenario
        scenario = {
            "name": name,
            "type": attack_type,
            "X": X,
            "y": y,
            "n_samples": n_samples,
            "intensity": intensity,
            "start_sample": start_sample,
        }

        self.attack_scenarios.append(scenario)

        return scenario

    def create_mixed_scenario(
        self,
        total_samples: int = 1000,
        normal_ratio: float = 0.7,
        attack_types: List[str] = None,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Create a mixed scenario with multiple attack types

        Args:
            total_samples: Total number of samples
            normal_ratio: Ratio of normal traffic
            attack_types: List of attack types to include

        Returns:
            X: Features
            y: Labels
        """
        if attack_types is None:
            attack_types = ["DoS", "Probe", "R2L", "U2R"]

        n_normal = int(total_samples * normal_ratio)
        n_attack_total = total_samples - n_normal

        # Generate normal traffic
        X_normal = self.create_normal_traffic(n_normal)
        y_normal = np.zeros(n_normal, dtype=int)

        # Generate each attack type
        X_attacks = []
        y_attacks = []

        for attack_type in attack_types:
            n_attack = n_attack_total // len(attack_types)
            if attack_type == "DoS":
                X = self.generate_dos_attack(n_attack)
            elif attack_type == "Probe":
                X = self.generate_probe_attack(n_attack)
            elif attack_type == "R2L":
                X = self.generate_r2l_attack(n_attack)
            elif attack_type == "U2R":
                X = self.generate_u2r_attack(n_attack)
            elif attack_type == "Web":
                X = self.generate_web_attack(n_attack)
            else:
                continue

            y = np.ones(n_attack, dtype=int)
            X_attacks.append(X)
            y_attacks.append(y)

        # Combine all data
        if X_attacks:
            X_attack = np.vstack(X_attacks)
            y_attack = np.concatenate(y_attacks)

            X_combined = np.vstack([X_normal, X_attack])
            y_combined = np.concatenate([y_normal, y_attack])
        else:
            X_combined = X_normal
            y_combined = y_normal

        # Shuffle
        indices = np.random.permutation(len(X_combined))
        X_combined = X_combined[indices]
        y_combined = y_combined[indices]

        return X_combined, y_combined

    def create_streaming_scenario(
        self,
        total_samples: int = 2000,
        attack_probability: float = 0.2,
        concept_drift: bool = True,
    ) -> np.ndarray:
        """
        Create a streaming scenario with evolving patterns

        Args:
            total_samples: Total number of samples
            attack_probability: Probability of attack
            concept_drift: Whether to introduce concept drift

        Returns:
            Streaming data with labels
        """
        X_data = []
        y_data = []

        # Create initial normal traffic
        X_normal = self.create_normal_traffic(total_samples // 2)
        y_normal = np.zeros(len(X_normal), dtype=int)

        # Create attack traffic
        n_attacks = int(total_samples * attack_probability)
        X_attack_types = []
        attack_labels = []

        for i in range(n_attacks):
            # Cycle through attack types
            attack_type = ["DoS", "Probe", "R2L", "U2R"][i % 4]
            intensity = 0.3 + np.random.random() * 0.6

            if attack_type == "DoS":
                X = self.generate_dos_attack(1, intensity)
            elif attack_type == "Probe":
                X = self.generate_probe_attack(1, intensity)
            elif attack_type == "R2L":
                X = self.generate_r2l_attack(1, intensity)
            elif attack_type == "U2R":
                X = self.generate_u2r_attack(1, intensity)

            X_attack_types.append(X)
            attack_labels.append(1)

        X_attacks = np.vstack(X_attack_types) if X_attack_types else np.array([])
        y_attacks = (
            np.array(attack_labels, dtype=int) if attack_labels else np.array([])
        )

        # Combine
        X_combined = (
            np.vstack([X_normal, X_attacks]) if len(X_attacks) > 0 else X_normal
        )
        y_combined = (
            np.concatenate([y_normal, y_attacks]) if len(y_attacks) > 0 else y_normal
        )

        # Shuffle
        indices = np.random.permutation(len(X_combined))
        X_combined = X_combined[indices]
        y_combined = y_combined[indices]

        # Simulate concept drift by changing feature values over time
        if concept_drift and len(X_combined) > 0:
            drift_points = np.random.choice(len(X_combined), size=5, replace=False)
            for point in drift_points:
                if point < len(X_combined):
                    # Shift features gradually
                    X_combined[point:, :5] += np.random.normal(
                        0, 0.1, size=(len(X_combined) - point, 5)
                    )

        return X_combined, y_combined


# Example usage
if __name__ == "__main__":
    simulator = AttackSimulator(n_features=41)

    # 1. Create a simple mixed scenario
    print("Creating mixed scenario...")
    X_mixed, y_mixed = simulator.create_mixed_scenario(
        total_samples=500, normal_ratio=0.7, attack_types=["DoS", "Probe"]
    )

    print(f"Mixed scenario: {len(X_mixed)} samples, {sum(y_mixed)} attacks")

    # 2. Create a streaming scenario
    print("\nCreating streaming scenario...")
    X_stream, y_stream = simulator.create_streaming_scenario(
        total_samples=1000, attack_probability=0.2, concept_drift=True
    )

    print(f"Streaming scenario: {len(X_stream)} samples, {sum(y_stream)} attacks")

    # 3. Create specific attack scenarios
    print("\nCreating individual attack scenarios...")

    scenarios = [
        ("DDoS Attack", "DoS", 100, 0.8),
        ("Port Scan", "Probe", 50, 0.6),
        ("Brute Force", "R2L", 75, 0.7),
        ("Privilege Escalation", "U2R", 30, 0.9),
    ]

    for name, attack_type, n_samples, intensity in scenarios:
        scenario = simulator.create_attack_scenario(
            name, attack_type, n_samples, intensity
        )
        print(f"Created {name}: {n_samples} samples, intensity {intensity}")
