"""
Tests for detection models module.
"""
import pytest
import numpy as np
import pandas as pd
import tempfile
import yaml
from pathlib import Path
from unittest.mock import patch, MagicMock
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.models.detection_models import DetectionModels
from src.models.baseline_models import (
    train_random_forest,
    train_isolation_forest,
    train_decision_tree,
    train_knn,
    evaluate_model,
    save_model,
)


class TestDetectionModels:
    """Test DetectionModels class."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'models': temp_directory,
                'processed_data': temp_directory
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
    def detection_models(self, mock_config):
        """Create DetectionModels instance with mock config."""
        return DetectionModels(config_path=mock_config)
    
    def test_detection_models_initialization(self, detection_models):
        """Test DetectionModels initialization."""
        assert detection_models.config is not None
        assert detection_models.models == {}
        assert detection_models.results == {}
        assert detection_models.best_model_name is None
        assert detection_models.best_score == 0
    
    def test_initialize_models(self, detection_models):
        """Test model initialization."""
        detection_models.initialize_models()
        
        assert 'random_forest' in detection_models.models
        assert 'decision_tree' in detection_models.models
        assert 'knn' in detection_models.models
        assert 'isolation_forest' in detection_models.models
        assert len(detection_models.models) == 4
    
    def test_train_model_random_forest(self, detection_models, sample_data):
        """Test training a single random forest model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        model = detection_models.train_model('random_forest', X_train, y_train)
        
        assert model is not None
        assert hasattr(model, 'predict')
    
    def test_train_model_decision_tree(self, detection_models, sample_data):
        """Test training a single decision tree model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        model = detection_models.train_model('decision_tree', X_train, y_train)
        
        assert model is not None
        assert hasattr(model, 'predict')
    
    def test_train_model_knn(self, detection_models, sample_data):
        """Test training a single KNN model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        model = detection_models.train_model('knn', X_train, y_train)
        
        assert model is not None
        assert hasattr(model, 'predict')
    
    def test_train_model_isolation_forest(self, detection_models, sample_data):
        """Test training isolation forest (unsupervised)."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        model = detection_models.train_model('isolation_forest', X_train, y_train)
        
        assert model is not None
        assert hasattr(model, 'predict')
    
    def test_train_model_invalid_name(self, detection_models, sample_data):
        """Test training with invalid model name."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        with pytest.raises(ValueError, match="Model invalid_model not initialized"):
            detection_models.train_model('invalid_model', X_train, y_train)
    
    def test_evaluate_model_random_forest(self, detection_models, sample_data):
        """Test evaluating random forest model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        detection_models.train_model('random_forest', X_train, y_train)
        
        metrics = detection_models.evaluate_model('random_forest', X_test, y_test)
        
        assert 'accuracy' in metrics
        assert 'precision' in metrics
        assert 'recall' in metrics
        assert 'f1_score' in metrics
        assert 'confusion_matrix' in metrics
        assert 'classification_report' in metrics
        assert 0 <= metrics['accuracy'] <= 1
        assert 0 <= metrics['precision'] <= 1
        assert 0 <= metrics['recall'] <= 1
        assert 0 <= metrics['f1_score'] <= 1
    
    def test_evaluate_model_isolation_forest(self, detection_models, sample_data):
        """Test evaluating isolation forest model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        detection_models.train_model('isolation_forest', X_train, y_train)
        
        metrics = detection_models.evaluate_model('isolation_forest', X_test, y_test)
        
        assert 'accuracy' in metrics
        assert 'f1_score' in metrics
        # Isolation forest predictions are converted to binary
        assert 0 <= metrics['accuracy'] <= 1
    
    def test_evaluate_model_invalid_name(self, detection_models, sample_data):
        """Test evaluating with invalid model name."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        with pytest.raises(ValueError, match="Model invalid_model not found"):
            detection_models.evaluate_model('invalid_model', X_test, y_test)
    
    def test_train_all_models(self, detection_models, sample_data):
        """Test training and evaluating all models."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        
        summary = detection_models.train_all_models(X_train, y_train, X_test, y_test)
        
        assert isinstance(summary, pd.DataFrame)
        assert len(summary) == 4  # 4 models
        assert 'model' in summary.columns
        assert 'accuracy' in summary.columns
        assert 'precision' in summary.columns
        assert 'recall' in summary.columns
        assert 'f1_score' in summary.columns
        assert detection_models.best_model_name is not None
        assert detection_models.best_score > 0
    
    def test_get_best_model(self, detection_models, sample_data):
        """Test retrieving the best model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        detection_models.train_all_models(X_train, y_train, X_test, y_test)
        
        best_model = detection_models.get_best_model()
        
        assert best_model is not None
        assert detection_models.best_model_name is not None
    
    def test_get_best_model_no_models_trained(self, detection_models):
        """Test getting best model when no models trained."""
        with pytest.raises(ValueError, match="No models have been trained yet"):
            detection_models.get_best_model()
    
    def test_load_model(self, detection_models, sample_data, temp_directory):
        """Test loading a saved model."""
        X_train, y_train, X_test, y_test = sample_data
        detection_models.initialize_models()
        detection_models.train_all_models(X_train, y_train, X_test, y_test)
        
        # Load the model
        loaded_model = detection_models.load_model('random_forest')
        
        assert loaded_model is not None
        assert hasattr(loaded_model, 'predict')
    
    def test_load_model_not_found(self, detection_models, temp_directory):
        """Test loading a model that doesn't exist."""
        with pytest.raises(FileNotFoundError, match="Model nonexistent_model not found"):
            detection_models.load_model('nonexistent_model')


class TestBaselineModels:
    """Test baseline model functions."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'models': temp_directory,
                'processed_data': temp_directory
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
    
    def test_train_random_forest(self, sample_data, mock_config):
        """Test training random forest."""
        with patch('src.models.baseline_models.config', 
                   yaml.safe_load(open(mock_config))):
            X_train, y_train, X_test, y_test = sample_data
            model = train_random_forest(pd.DataFrame(X_train), pd.Series(y_train))
            
            assert model is not None
            assert hasattr(model, 'predict')
    
    def test_train_decision_tree(self, sample_data, mock_config):
        """Test training decision tree."""
        with patch('src.models.baseline_models.config',
                   yaml.safe_load(open(mock_config))):
            X_train, y_train, X_test, y_test = sample_data
            model = train_decision_tree(pd.DataFrame(X_train), pd.Series(y_train))
            
            assert model is not None
            assert hasattr(model, 'predict')
    
    def test_train_knn(self, sample_data, mock_config):
        """Test training KNN."""
        with patch('src.models.baseline_models.config',
                   yaml.safe_load(open(mock_config))):
            X_train, y_train, X_test, y_test = sample_data
            model = train_knn(pd.DataFrame(X_train), pd.Series(y_train))
            
            assert model is not None
            assert hasattr(model, 'predict')
    
    def test_train_isolation_forest(self, sample_data, mock_config):
        """Test training isolation forest."""
        with patch('src.models.baseline_models.config',
                   yaml.safe_load(open(mock_config))):
            X_train, y_train, X_test, y_test = sample_data
            model = train_isolation_forest(pd.DataFrame(X_train))
            
            assert model is not None
            assert hasattr(model, 'predict')
    
    def test_evaluate_model(self, sample_data):
        """Test model evaluation."""
        from sklearn.ensemble import RandomForestClassifier
        
        X_train, y_train, X_test, y_test = sample_data
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        model.fit(X_train, y_train)
        
        metrics = evaluate_model(model, pd.DataFrame(X_test), pd.Series(y_test))
        
        assert 'accuracy' in metrics
        assert 'precision' in metrics
        assert 'recall' in metrics
        assert 'f1_score' in metrics
        assert 'confusion_matrix' in metrics
        assert 'classification_report' in metrics
        assert 0 <= metrics['accuracy'] <= 1
    
    def test_save_model(self, mock_model, temp_directory):
        """Test model saving."""
        with patch('src.models.baseline_models.MODELS_PATH', Path(temp_directory)):
            save_model(mock_model, 'test_model')
            
            model_path = Path(temp_directory) / 'test_model.pkl'
            assert model_path.exists()
