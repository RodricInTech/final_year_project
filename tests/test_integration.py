"""
Integration tests for ACDS components.
"""
import pytest
import numpy as np
import pandas as pd
import tempfile
import yaml
import os
import sys
from pathlib import Path
from unittest.mock import patch

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.preprocessing.data_preprocessor import DataPreprocessor
from src.models.detection_models import DetectionModels
from src.simulation.attack_simulator import AttackSimulator
from src.response.response_handler import ResponseHandler, AutomatedResponseSystem
from src.response.automated_actions import AutomatedActions


class TestPreprocessingToModelPipeline:
    """Test integration between preprocessing and model components."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
            },
            'models': {
                'random_forest': {'n_estimators': 10, 'random_state': 42},
                'decision_tree': {'random_state': 42},
                'knn': {'n_neighbors': 5},
                'isolation_forest': {'contamination': 0.1, 'random_state': 42}
            },
            'preprocessing': {
                'test_size': 0.2,
                'random_state': 42
            }
        }
        
        config_path = os.path.join(temp_directory, 'params.yaml')
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f)
        return config_path
    
    @pytest.fixture
    def sample_train_csv(self, temp_directory):
        """Create sample training CSV file."""
        np.random.seed(42)
        df = pd.DataFrame({
            'feature1': np.random.rand(100),
            'feature2': np.random.rand(100),
            'feature3': np.random.rand(100),
            'feature4': np.random.rand(100),
            'label': np.random.randint(0, 2, 100)
        })
        csv_path = os.path.join(temp_directory, 'train.csv')
        df.to_csv(csv_path, index=False)
        return csv_path
    
    @pytest.fixture
    def sample_test_csv(self, temp_directory):
        """Create sample test CSV file."""
        np.random.seed(43)
        df = pd.DataFrame({
            'feature1': np.random.rand(20),
            'feature2': np.random.rand(20),
            'feature3': np.random.rand(20),
            'feature4': np.random.rand(20),
            'label': np.random.randint(0, 2, 20)
        })
        csv_path = os.path.join(temp_directory, 'test.csv')
        df.to_csv(csv_path, index=False)
        return csv_path
    
    def test_full_preprocessing_to_model_pipeline(self, mock_config, sample_train_csv, sample_test_csv):
        """Test complete pipeline from preprocessing to model training."""
        # Preprocess data
        preprocessor = DataPreprocessor(config_path=mock_config)
        data = preprocessor.preprocess(sample_train_csv, sample_test_csv, feature_selection=False)
        
        # Train models
        detector = DetectionModels(config_path=mock_config)
        detector.initialize_models()
        summary = detector.train_all_models(
            data['X_train'].values,
            data['y_train'].values,
            data['X_test'].values,
            data['y_test'].values
        )
        
        # Verify pipeline worked
        assert isinstance(summary, pd.DataFrame)
        assert len(summary) == 4  # 4 models
        assert detector.best_model_name is not None
        assert detector.best_score > 0


class TestModelToResponsePipeline:
    """Test integration between model detection and response system."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
            },
            'models': {
                'random_forest': {'n_estimators': 10, 'random_state': 42},
                'decision_tree': {'random_state': 42},
                'knn': {'n_neighbors': 5},
                'isolation_forest': {'contamination': 0.1, 'random_state': 42}
            },
            'preprocessing': {
                'test_size': 0.2,
                'random_state': 42
            }
        }
        
        config_path = os.path.join(temp_directory, 'params.yaml')
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f)
        return config_path
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_response_logs.json')
    
    def test_model_detection_to_response(self, mock_config, temp_log_file):
        """Test pipeline from model detection to response handling."""
        # Train a simple model
        np.random.seed(42)
        X_train = np.random.rand(100, 5)
        y_train = np.random.randint(0, 2, 100)
        X_test = np.random.rand(10, 5)
        y_test = np.random.randint(0, 2, 10)
        
        detector = DetectionModels(config_path=mock_config)
        detector.initialize_models()
        detector.train_all_models(X_train, y_train, X_test, y_test)
        
        # Get predictions
        best_model = detector.get_best_model()
        predictions = best_model.predict(X_test)
        
        # Create response system
        response_handler = ResponseHandler(log_file=temp_log_file)
        auto_response = AutomatedResponseSystem(response_handler)
        
        # Process alerts based on predictions
        for i, (pred, true) in enumerate(zip(predictions, y_test)):
            if pred == 1:  # Attack detected
                alert = {
                    'ip_address': f'192.168.1.{i}',
                    'threat_score': 0.8 if pred == true else 0.6,
                    'detection_type': 'anomaly',
                    'description': f'Attack detected for sample {i}'
                }
                response = auto_response.handle_alert(alert)
                assert response is not None
        
        # Verify response system worked
        stats = response_handler.get_alert_statistics()
        assert stats['total_alerts'] > 0


class TestSimulationToDetectionPipeline:
    """Test integration between attack simulation and detection."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
            },
            'models': {
                'random_forest': {'n_estimators': 10, 'random_state': 42},
                'decision_tree': {'random_state': 42},
                'knn': {'n_neighbors': 5},
                'isolation_forest': {'contamination': 0.1, 'random_state': 42}
            },
            'preprocessing': {
                'test_size': 0.2,
                'random_state': 42
            }
        }
        
        config_path = os.path.join(temp_directory, 'params.yaml')
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f)
        return config_path
    
    def test_attack_simulation_to_detection(self, mock_config):
        """Test pipeline from attack simulation to detection."""
        # Generate attack data
        simulator = AttackSimulator(n_features=10, random_state=42)
        X_train, y_train = simulator.create_mixed_scenario(
            total_samples=200,
            normal_ratio=0.7,
            attack_types=["DoS", "Probe"]
        )
        
        # Train detection model
        detector = DetectionModels(config_path=mock_config)
        detector.initialize_models()
        
        # Split data for training
        split_idx = int(0.8 * len(X_train))
        X_train_split = X_train[:split_idx]
        y_train_split = y_train[:split_idx]
        X_test_split = X_train[split_idx:]
        y_test_split = y_train[split_idx:]
        
        summary = detector.train_all_models(
            X_train_split, y_train_split, X_test_split, y_test_split
        )
        
        # Verify detection worked
        assert isinstance(summary, pd.DataFrame)
        assert len(summary) == 4
        assert detector.best_model_name is not None


class TestEndToEndPipeline:
    """Test complete end-to-end pipeline."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
            },
            'models': {
                'random_forest': {'n_estimators': 10, 'random_state': 42},
                'decision_tree': {'random_state': 42},
                'knn': {'n_neighbors': 5},
                'isolation_forest': {'contamination': 0.1, 'random_state': 42}
            },
            'preprocessing': {
                'test_size': 0.2,
                'random_state': 42
            }
        }
        
        config_path = os.path.join(temp_directory, 'params.yaml')
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f)
        return config_path
    
    @pytest.fixture
    def sample_train_csv(self, temp_directory):
        """Create sample training CSV file."""
        np.random.seed(42)
        df = pd.DataFrame({
            'feature1': np.random.rand(100),
            'feature2': np.random.rand(100),
            'feature3': np.random.rand(100),
            'label': np.random.randint(0, 2, 100)
        })
        csv_path = os.path.join(temp_directory, 'train.csv')
        df.to_csv(csv_path, index=False)
        return csv_path
    
    @pytest.fixture
    def sample_test_csv(self, temp_directory):
        """Create sample test CSV file."""
        np.random.seed(43)
        df = pd.DataFrame({
            'feature1': np.random.rand(20),
            'feature2': np.random.rand(20),
            'feature3': np.random.rand(20),
            'label': np.random.randint(0, 2, 20)
        })
        csv_path = os.path.join(temp_directory, 'test.csv')
        df.to_csv(csv_path, index=False)
        return csv_path
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_e2e_logs.json')
    
    def test_complete_end_to_end_pipeline(self, mock_config, sample_train_csv, sample_test_csv, temp_log_file):
        """Test complete pipeline from data preprocessing to response handling."""
        # Step 1: Preprocess data
        preprocessor = DataPreprocessor(config_path=mock_config)
        data = preprocessor.preprocess(sample_train_csv, sample_test_csv, feature_selection=False)
        
        # Step 2: Train detection models
        detector = DetectionModels(config_path=mock_config)
        detector.initialize_models()
        summary = detector.train_all_models(
            data['X_train'].values,
            data['y_train'].values,
            data['X_test'].values,
            data['y_test'].values
        )
        
        # Step 3: Get best model and make predictions
        best_model = detector.get_best_model()
        predictions = best_model.predict(data['X_test'].values)
        
        # Step 4: Set up response system
        response_handler = ResponseHandler(log_file=temp_log_file)
        auto_response = AutomatedResponseSystem(response_handler)
        
        # Step 5: Process detections through response system
        alert_count = 0
        for i, (pred, true) in enumerate(zip(predictions, data['y_test'].values)):
            if pred == 1:  # Attack detected
                alert = {
                    'ip_address': f'192.168.1.{i}',
                    'threat_score': 0.85 if pred == true else 0.65,
                    'detection_type': 'anomaly',
                    'description': f'Security alert for sample {i}'
                }
                response = auto_response.handle_alert(alert)
                if response:
                    alert_count += 1
        
        # Step 6: Verify complete pipeline
        assert isinstance(summary, pd.DataFrame)
        assert len(summary) == 4
        assert detector.best_model_name is not None
        assert alert_count >= 0
        
        stats = response_handler.get_alert_statistics()
        assert stats['total_alerts'] == alert_count


class TestAutomatedActionsIntegration:
    """Test integration of automated actions with response system."""
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_actions_integration.log')
    
    def test_response_handler_with_automated_actions(self, temp_log_file):
        """Test integration between response handler and automated actions."""
        response_handler = ResponseHandler(log_file=temp_log_file)
        automated_actions = AutomatedActions(log_file=temp_log_file)
        
        # Process an alert that triggers automated response
        alert = {
            'ip_address': '192.168.1.100',
            'threat_score': 0.9,
            'detection_type': 'dos_attack',
            'description': 'DoS attack detected'
        }
        
        response = response_handler.process_alert(alert)
        
        # Execute automated response plan
        context = {'ip_address': '192.168.1.100'}
        actions = automated_actions.execute_response_plan('dos_attack', context)
        
        # Verify integration
        assert response['action_taken'] == 'block_ip'
        assert len(actions) == 3  # DoS plan has 3 actions
        assert actions[0]['action_type'] == 'block_ip'
        
        # Check that both systems logged their actions
        stats = response_handler.get_alert_statistics()
        action_stats = automated_actions.get_action_statistics()
        
        assert stats['total_alerts'] == 1
        assert action_stats['total_actions'] == 3


@pytest.mark.slow
class TestPerformanceIntegration:
    """Performance tests for integrated components."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
            },
            'models': {
                'random_forest': {'n_estimators': 10, 'random_state': 42},
                'decision_tree': {'random_state': 42},
                'knn': {'n_neighbors': 5},
                'isolation_forest': {'contamination': 0.1, 'random_state': 42}
            },
            'preprocessing': {
                'test_size': 0.2,
                'random_state': 42
            }
        }
        
        config_path = os.path.join(temp_directory, 'params.yaml')
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f)
        return config_path
    
    def test_large_scale_integration(self, mock_config):
        """Test integration with large-scale data."""
        # Generate large dataset
        simulator = AttackSimulator(n_features=20, random_state=42)
        X_large, y_large = simulator.create_mixed_scenario(
            total_samples=1000,
            normal_ratio=0.8,
            attack_types=["DoS", "Probe", "R2L", "U2R"]
        )
        
        # Train on large dataset
        detector = DetectionModels(config_path=mock_config)
        detector.initialize_models()
        
        split_idx = int(0.8 * len(X_large))
        summary = detector.train_all_models(
            X_large[:split_idx], y_large[:split_idx],
            X_large[split_idx:], y_large[split_idx:]
        )
        
        # Verify it handles large data
        assert isinstance(summary, pd.DataFrame)
        assert len(summary) == 4
        assert detector.best_model_name is not None
