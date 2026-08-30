"""
Tests for simulation module.
"""
import pytest
import numpy as np
import pandas as pd
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.simulation.attack_simulator import AttackSimulator, AttackScenario


class TestAttackSimulator:
    """Test AttackSimulator class."""
    
    @pytest.fixture
    def attack_simulator(self):
        """Create AttackSimulator instance."""
        return AttackSimulator(n_features=41, random_state=42)
    
    def test_attack_simulator_initialization(self, attack_simulator):
        """Test AttackSimulator initialization."""
        assert attack_simulator.n_features == 41
        assert attack_simulator.random_state == 42
        assert attack_simulator.attack_scenarios == []
    
    def test_create_normal_traffic(self, attack_simulator):
        """Test normal traffic generation."""
        n_samples = 100
        X_normal = attack_simulator.create_normal_traffic(n_samples)
        
        assert X_normal.shape == (n_samples, 41)
        assert X_normal.shape[1] == attack_simulator.n_features
        assert np.all(X_normal >= 0)  # All values should be non-negative
    
    def test_generate_dos_attack(self, attack_simulator):
        """Test DoS attack generation."""
        n_samples = 50
        intensity = 0.7
        
        X_dos = attack_simulator.generate_dos_attack(n_samples, intensity)
        
        assert X_dos.shape == (n_samples, 41)
        assert X_dos.shape[1] == attack_simulator.n_features
        # DoS attacks should have higher values in specific features
        assert X_dos[:, 0].mean() > 0  # duration feature
        assert X_dos[:, 22].mean() > 0  # count feature
    
    def test_generate_probe_attack(self, attack_simulator):
        """Test Probe attack generation."""
        n_samples = 40
        intensity = 0.5
        
        X_probe = attack_simulator.generate_probe_attack(n_samples, intensity)
        
        assert X_probe.shape == (n_samples, 41)
        assert X_probe.shape[1] == attack_simulator.n_features
        # Probe attacks should modify specific features
        assert X_probe[:, 2].mean() > 0  # service feature
    
    def test_generate_r2l_attack(self, attack_simulator):
        """Test R2L attack generation."""
        n_samples = 30
        intensity = 0.8
        
        X_r2l = attack_simulator.generate_r2l_attack(n_samples, intensity)
        
        assert X_r2l.shape == (n_samples, 41)
        assert X_r2l.shape[1] == attack_simulator.n_features
        # R2L attacks should modify login-related features
        assert X_r2l[:, 10].mean() > 0  # num_failed_logins
    
    def test_generate_u2r_attack(self, attack_simulator):
        """Test U2R attack generation."""
        n_samples = 20
        intensity = 0.9
        
        X_u2r = attack_simulator.generate_u2r_attack(n_samples, intensity)
        
        assert X_u2r.shape == (n_samples, 41)
        assert X_u2r.shape[1] == attack_simulator.n_features
        # U2R attacks should modify privilege-related features
        assert X_u2r[:, 12].mean() > 0  # num_compromised
    
    def test_generate_web_attack(self, attack_simulator):
        """Test Web attack generation."""
        n_samples = 25
        intensity = 0.6
        
        X_web = attack_simulator.generate_web_attack(n_samples, intensity)
        
        assert X_web.shape == (n_samples, 41)
        assert X_web.shape[1] == attack_simulator.n_features
        # Web attacks should modify web-related features
        assert X_web[:, 4].mean() > 0  # src_bytes
    
    def test_create_attack_scenario_dos(self, attack_simulator):
        """Test creating a DoS attack scenario."""
        scenario = attack_simulator.create_attack_scenario(
            name="Test DoS",
            attack_type="DoS",
            n_samples=50,
            intensity=0.7
        )
        
        assert scenario['name'] == "Test DoS"
        assert scenario['type'] == "DoS"
        assert scenario['n_samples'] == 50
        assert scenario['intensity'] == 0.7
        assert scenario['X'].shape == (50, 41)
        assert len(scenario['y']) == 50
        assert np.all(scenario['y'] == 1)  # All attack labels
        assert len(attack_simulator.attack_scenarios) == 1
    
    def test_create_attack_scenario_probe(self, attack_simulator):
        """Test creating a Probe attack scenario."""
        scenario = attack_simulator.create_attack_scenario(
            name="Test Probe",
            attack_type="Probe",
            n_samples=30,
            intensity=0.5
        )
        
        assert scenario['type'] == "Probe"
        assert scenario['X'].shape == (30, 41)
        assert np.all(scenario['y'] == 1)
    
    def test_create_attack_scenario_invalid_type(self, attack_simulator):
        """Test creating scenario with invalid attack type."""
        with pytest.raises(ValueError, match="Unknown attack type"):
            attack_simulator.create_attack_scenario(
                name="Invalid",
                attack_type="InvalidType",
                n_samples=50,
                intensity=0.5
            )
    
    def test_create_mixed_scenario(self, attack_simulator):
        """Test creating mixed scenario with multiple attack types."""
        X_mixed, y_mixed = attack_simulator.create_mixed_scenario(
            total_samples=200,
            normal_ratio=0.7,
            attack_types=["DoS", "Probe"]
        )
        
        assert X_mixed.shape[0] == 200
        assert X_mixed.shape[1] == 41
        assert len(y_mixed) == 200
        # Approximately 30% should be attacks (200 * 0.3 = 60)
        attack_count = np.sum(y_mixed)
        assert 50 <= attack_count <= 70  # Allow some variance
    
    def test_create_mixed_scenario_default_attack_types(self, attack_simulator):
        """Test mixed scenario with default attack types."""
        X_mixed, y_mixed = attack_simulator.create_mixed_scenario(
            total_samples=100,
            normal_ratio=0.8
        )
        
        assert X_mixed.shape[0] == 100
        assert len(y_mixed) == 100
        # Should include all default attack types
        assert np.sum(y_mixed) > 0  # Should have some attacks
    
    def test_create_mixed_scenario_no_attacks(self, attack_simulator):
        """Test mixed scenario with no attack types."""
        X_mixed, y_mixed = attack_simulator.create_mixed_scenario(
            total_samples=100,
            normal_ratio=1.0,
            attack_types=[]
        )
        
        assert X_mixed.shape[0] == 100
        assert np.sum(y_mixed) == 0  # No attacks
    
    def test_create_streaming_scenario(self, attack_simulator):
        """Test creating streaming scenario."""
        X_stream, y_stream = attack_simulator.create_streaming_scenario(
            total_samples=500,
            attack_probability=0.2,
            concept_drift=True
        )
        
        assert X_stream.shape[0] == 500
        assert X_stream.shape[1] == 41
        assert len(y_stream) == 500
        # Approximately 20% should be attacks
        attack_count = np.sum(y_stream)
        assert 80 <= attack_count <= 120  # Allow some variance
    
    def test_create_streaming_scenario_no_concept_drift(self, attack_simulator):
        """Test streaming scenario without concept drift."""
        X_stream, y_stream = attack_simulator.create_streaming_scenario(
            total_samples=300,
            attack_probability=0.1,
            concept_drift=False
        )
        
        assert X_stream.shape[0] == 300
        assert len(y_stream) == 300
        # Should still have attacks but no concept drift
        assert np.sum(y_stream) > 0
    
    def test_create_streaming_scenario_high_attack_probability(self, attack_simulator):
        """Test streaming scenario with high attack probability."""
        X_stream, y_stream = attack_simulator.create_streaming_scenario(
            total_samples=200,
            attack_probability=0.5,
            concept_drift=True
        )
        
        assert X_stream.shape[0] == 200
        # Approximately 50% should be attacks
        attack_count = np.sum(y_stream)
        assert 80 <= attack_count <= 120  # Allow some variance
    
    def test_attack_scenario_storage(self, attack_simulator):
        """Test that attack scenarios are stored correctly."""
        # Create multiple scenarios
        attack_simulator.create_attack_scenario("Scenario1", "DoS", 30, 0.5)
        attack_simulator.create_attack_scenario("Scenario2", "Probe", 20, 0.7)
        attack_simulator.create_attack_scenario("Scenario3", "R2L", 15, 0.6)
        
        assert len(attack_simulator.attack_scenarios) == 3
        assert attack_simulator.attack_scenarios[0]['name'] == "Scenario1"
        assert attack_simulator.attack_scenarios[1]['name'] == "Scenario2"
        assert attack_simulator.attack_scenarios[2]['name'] == "Scenario3"
    
    def test_random_state_consistency(self):
        """Test that random state produces consistent results."""
        simulator1 = AttackSimulator(n_features=10, random_state=42)
        simulator2 = AttackSimulator(n_features=10, random_state=42)
        
        X1 = simulator1.create_normal_traffic(50)
        X2 = simulator2.create_normal_traffic(50)
        
        np.testing.assert_array_equal(X1, X2)
    
    def test_different_n_features(self):
        """Test simulator with different number of features."""
        simulator = AttackSimulator(n_features=20, random_state=42)
        
        X_normal = simulator.create_normal_traffic(30)
        X_dos = simulator.generate_dos_attack(20, 0.5)
        
        assert X_normal.shape[1] == 20
        assert X_dos.shape[1] == 20
    
    def test_attack_intensity_scaling(self, attack_simulator):
        """Test that attack intensity affects the generated data."""
        X_low = attack_simulator.generate_dos_attack(30, intensity=0.2)
        X_high = attack_simulator.generate_dos_attack(30, intensity=0.9)
        
        # Higher intensity should produce higher values in modified features
        assert X_high[:, 0].mean() > X_low[:, 0].mean()
        assert X_high[:, 22].mean() > X_low[:, 22].mean()
    
    def test_scenario_data_integrity(self, attack_simulator):
        """Test that scenario data maintains integrity."""
        scenario = attack_simulator.create_attack_scenario(
            name="Integrity Test",
            attack_type="DoS",
            n_samples=100,
            intensity=0.6,
            start_sample=50
        )
        
        # Check that all required fields are present
        required_fields = ['name', 'type', 'X', 'y', 'n_samples', 'intensity', 'start_sample']
        for field in required_fields:
            assert field in scenario
        
        # Check data types
        assert isinstance(scenario['X'], np.ndarray)
        assert isinstance(scenario['y'], np.ndarray)
        assert isinstance(scenario['n_samples'], int)
        assert isinstance(scenario['intensity'], float)


class TestAttackScenario:
    """Test AttackScenario dataclass."""
    
    def test_attack_scenario_creation(self):
        """Test creating an AttackScenario instance."""
        scenario = AttackScenario(
            name="Test Scenario",
            attack_type="DoS",
            severity=0.8,
            duration=100,
            intensity=0.7,
            description="A test DoS attack scenario"
        )
        
        assert scenario.name == "Test Scenario"
        assert scenario.attack_type == "DoS"
        assert scenario.severity == 0.8
        assert scenario.duration == 100
        assert scenario.intensity == 0.7
        assert scenario.description == "A test DoS attack scenario"
    
    def test_attack_scenario_defaults(self):
        """Test AttackScenario with reasonable values."""
        scenario = AttackScenario(
            name="Default Test",
            attack_type="Probe",
            severity=0.5,
            duration=50,
            intensity=0.5,
            description="Default test scenario"
        )
        
        # Test that values are within expected ranges
        assert 0 <= scenario.severity <= 1
        assert 0 <= scenario.intensity <= 1
        assert scenario.duration > 0
        assert scenario.attack_type in ["DoS", "Probe", "R2L", "U2R", "Web"]


@pytest.mark.slow
class TestAttackSimulatorPerformance:
    """Performance tests for attack simulator."""
    
    def test_large_scenario_generation(self):
        """Test generating large scenarios."""
        simulator = AttackSimulator(n_features=41, random_state=42)
        
        # Generate large mixed scenario
        X_large, y_large = simulator.create_mixed_scenario(
            total_samples=10000,
            normal_ratio=0.8,
            attack_types=["DoS", "Probe", "R2L", "U2R"]
        )
        
        assert X_large.shape[0] == 10000
        assert len(y_large) == 10000
    
    def test_streaming_scenario_performance(self):
        """Test streaming scenario generation performance."""
        simulator = AttackSimulator(n_features=41, random_state=42)
        
        X_stream, y_stream = simulator.create_streaming_scenario(
            total_samples=5000,
            attack_probability=0.15,
            concept_drift=True
        )
        
        assert X_stream.shape[0] == 5000
        assert len(y_stream) == 5000
