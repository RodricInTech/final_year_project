"""
Tests for utils module.
"""
import pytest
import numpy as np
import pandas as pd
import tempfile
import os
import sys
import logging
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.utils.logger import setup_logging, LoggerAdapter, get_logger
from src.utils.metrics import (
    MetricsCalculator,
    plot_metrics_comparison,
    calculate_threshold_metrics
)


class TestLogger:
    """Test logger utilities."""
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_acds.log')
    
    def test_setup_logging(self, temp_log_file):
        """Test logging setup."""
        setup_logging(log_file=temp_log_file, level='INFO', console=False)
        
        assert os.path.exists(temp_log_file)
        
        # Test that logger works
        logger = logging.getLogger(__name__)
        logger.info("Test message")
        
        with open(temp_log_file, 'r') as f:
            content = f.read()
        
        assert "Test message" in content
    
    def test_setup_logging_with_console(self, temp_log_file, capsys):
        """Test logging setup with console output."""
        setup_logging(log_file=temp_log_file, level='INFO', console=True)
        
        logger = logging.getLogger(__name__)
        logger.info("Console test message")
        
        captured = capsys.readouterr()
        assert "Console test message" in captured.out
    
    def test_setup_logging_different_levels(self, temp_log_file):
        """Test logging setup with different levels."""
        setup_logging(log_file=temp_log_file, level='DEBUG', console=False)
        
        logger = logging.getLogger(__name__)
        logger.debug("Debug message")
        logger.info("Info message")
        
        with open(temp_log_file, 'r') as f:
            content = f.read()
        
        assert "Debug message" in content
        assert "Info message" in content
    
    def test_logger_adapter(self):
        """Test LoggerAdapter functionality."""
        base_logger = logging.getLogger('test_logger')
        adapter = LoggerAdapter(base_logger, {'component': 'TestComponent'})
        
        # Test that component is added to messages
        with patch.object(base_logger, 'info') as mock_info:
            adapter.info("Test message")
            mock_info.assert_called_once()
            call_args = mock_info.call_args[0][0]
            assert "[TestComponent]" in call_args
    
    def test_get_logger_with_component(self):
        """Test get_logger with component context."""
        logger = get_logger('test_logger', component='TestComponent')
        
        assert isinstance(logger, LoggerAdapter)
        assert logger.extra['component'] == 'TestComponent'
    
    def test_get_logger_without_component(self):
        """Test get_logger without component context."""
        logger = get_logger('test_logger')
        
        assert isinstance(logger, logging.Logger)
        assert not isinstance(logger, LoggerAdapter)


class TestMetricsCalculator:
    """Test MetricsCalculator class."""
    
    @pytest.fixture
    def sample_predictions(self):
        """Create sample predictions for testing."""
        np.random.seed(42)
        y_true = np.array([0, 1, 0, 1, 0, 1, 0, 1, 0, 1])
        y_pred = np.array([0, 1, 0, 1, 0, 0, 0, 1, 1, 1])
        y_proba = np.array([0.1, 0.9, 0.2, 0.8, 0.3, 0.4, 0.1, 0.7, 0.6, 0.9])
        return y_true, y_pred, y_proba
    
    def test_calculate_basic_metrics(self, sample_predictions):
        """Test basic metrics calculation."""
        y_true, y_pred, y_proba = sample_predictions
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        
        assert 'accuracy' in metrics
        assert 'precision' in metrics
        assert 'recall' in metrics
        assert 'f1_score' in metrics
        assert 0 <= metrics['accuracy'] <= 1
        assert 0 <= metrics['precision'] <= 1
        assert 0 <= metrics['recall'] <= 1
        assert 0 <= metrics['f1_score'] <= 1
    
    def test_calculate_basic_metrics_weighted(self, sample_predictions):
        """Test basic metrics with weighted averaging."""
        y_true, y_pred, y_proba = sample_predictions
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred, average='weighted')
        
        assert 'accuracy' in metrics
        assert 0 <= metrics['accuracy'] <= 1
    
    def test_calculate_confusion_matrix(self, sample_predictions):
        """Test confusion matrix calculation."""
        y_true, y_pred, y_proba = sample_predictions
        
        cm = MetricsCalculator.calculate_confusion_matrix(y_true, y_pred)
        
        assert isinstance(cm, np.ndarray)
        assert cm.shape == (2, 2)  # Binary classification
    
    def test_calculate_roc_metrics(self, sample_predictions):
        """Test ROC metrics calculation."""
        y_true, y_pred, y_proba = sample_predictions
        
        roc_metrics = MetricsCalculator.calculate_roc_metrics(y_true, y_proba)
        
        assert 'fpr' in roc_metrics
        assert 'tpr' in roc_metrics
        assert 'thresholds' in roc_metrics
        assert 'auc' in roc_metrics
        assert 0 <= roc_metrics['auc'] <= 1
        assert len(roc_metrics['fpr']) == len(roc_metrics['tpr'])
    
    def test_calculate_precision_recall(self, sample_predictions):
        """Test precision-recall metrics calculation."""
        y_true, y_pred, y_proba = sample_predictions
        
        pr_metrics = MetricsCalculator.calculate_precision_recall(y_true, y_proba)
        
        assert 'precision' in pr_metrics
        assert 'recall' in pr_metrics
        assert 'thresholds' in pr_metrics
        assert 'pr_auc' in pr_metrics
        assert 0 <= pr_metrics['pr_auc'] <= 1
        assert len(pr_metrics['precision']) == len(pr_metrics['recall'])
    
    def test_calculate_detection_rate(self, sample_predictions):
        """Test detection rate calculation."""
        y_true, y_pred, y_proba = sample_predictions
        
        detection_rate = MetricsCalculator.calculate_detection_rate(y_true, y_pred)
        
        assert 0 <= detection_rate <= 1
        assert isinstance(detection_rate, float)
    
    def test_calculate_detection_rate_no_attacks(self):
        """Test detection rate when no attacks present."""
        y_true = np.array([0, 0, 0, 0])
        y_pred = np.array([0, 0, 0, 0])
        
        detection_rate = MetricsCalculator.calculate_detection_rate(y_true, y_pred)
        
        assert detection_rate == 0.0
    
    def test_calculate_false_positive_rate(self, sample_predictions):
        """Test false positive rate calculation."""
        y_true, y_pred, y_proba = sample_predictions
        
        fpr = MetricsCalculator.calculate_false_positive_rate(y_true, y_pred)
        
        assert 0 <= fpr <= 1
        assert isinstance(fpr, float)
    
    def test_calculate_false_positive_rate_no_normal(self):
        """Test false positive rate when no normal traffic present."""
        y_true = np.array([1, 1, 1, 1])
        y_pred = np.array([1, 1, 1, 1])
        
        fpr = MetricsCalculator.calculate_false_positive_rate(y_true, y_pred)
        
        assert fpr == 0.0
    
    def test_calculate_adaptive_metrics(self):
        """Test adaptive metrics calculation."""
        predictions = [
            {'prediction': 1, 'true_label': 1, 'confidence': 0.9},
            {'prediction': 0, 'true_label': 0, 'confidence': 0.8},
            {'prediction': 1, 'true_label': 1, 'confidence': 0.7},
            {'prediction': 0, 'true_label': 1, 'confidence': 0.4},
            {'prediction': 1, 'true_label': 0, 'confidence': 0.6},
        ]
        
        metrics = MetricsCalculator.calculate_adaptive_metrics(predictions)
        
        assert 'accuracy' in metrics
        assert 'precision' in metrics
        assert 'recall' in metrics
        assert 'f1_score' in metrics
        assert 'detection_rate' in metrics
        assert 'false_positive_rate' in metrics
        assert 'average_confidence' in metrics
        assert 'confidence_std' in metrics
        assert 0 <= metrics['accuracy'] <= 1
        assert 0 <= metrics['detection_rate'] <= 1
        assert 0 <= metrics['false_positive_rate'] <= 1


class TestPlotMetricsComparison:
    """Test metrics comparison plotting function."""
    
    @pytest.fixture
    def sample_metrics_dict(self):
        """Create sample metrics dictionary for testing."""
        return {
            'RandomForest': {
                'accuracy': 0.95,
                'precision': 0.93,
                'recall': 0.91,
                'f1_score': 0.92
            },
            'DecisionTree': {
                'accuracy': 0.88,
                'precision': 0.85,
                'recall': 0.87,
                'f1_score': 0.86
            },
            'KNN': {
                'accuracy': 0.90,
                'precision': 0.89,
                'recall': 0.88,
                'f1_score': 0.88
            }
        }
    
    def test_plot_metrics_comparison(self, sample_metrics_dict, temp_directory):
        """Test metrics comparison plotting."""
        save_path = os.path.join(temp_directory, 'test_metrics_comparison.png')
        
        plot_metrics_comparison(sample_metrics_dict, save_path=save_path)
        
        assert os.path.exists(save_path)
    
    def test_plot_metrics_comparison_no_save(self, sample_metrics_dict):
        """Test metrics comparison plotting without saving."""
        # Should not raise an error
        plot_metrics_comparison(sample_metrics_dict, save_path=None)


class TestCalculateThresholdMetrics:
    """Test threshold metrics calculation function."""
    
    @pytest.fixture
    def sample_predictions(self):
        """Create sample predictions for testing."""
        np.random.seed(42)
        y_true = np.array([0, 1, 0, 1, 0, 1, 0, 1, 0, 1])
        y_proba = np.array([0.1, 0.9, 0.2, 0.8, 0.3, 0.4, 0.1, 0.7, 0.6, 0.9])
        return y_true, y_proba
    
    def test_calculate_threshold_metrics_default(self, sample_predictions):
        """Test threshold metrics calculation with default thresholds."""
        y_true, y_proba = sample_predictions
        
        result_df = calculate_threshold_metrics(y_true, y_proba)
        
        assert isinstance(result_df, pd.DataFrame)
        assert 'threshold' in result_df.columns
        assert 'accuracy' in result_df.columns
        assert 'precision' in result_df.columns
        assert 'recall' in result_df.columns
        assert 'f1_score' in result_df.columns
        assert len(result_df) == 9  # Default thresholds from 0.1 to 0.9
    
    def test_calculate_threshold_metrics_custom(self, sample_predictions):
        """Test threshold metrics calculation with custom thresholds."""
        y_true, y_proba = sample_predictions
        custom_thresholds = np.array([0.3, 0.5, 0.7])
        
        result_df = calculate_threshold_metrics(y_true, y_proba, custom_thresholds)
        
        assert isinstance(result_df, pd.DataFrame)
        assert len(result_df) == 3
        assert list(result_df['threshold']) == [0.3, 0.5, 0.7]
    
    def test_calculate_threshold_metrics_values(self, sample_predictions):
        """Test that threshold metrics produce valid values."""
        y_true, y_proba = sample_predictions
        
        result_df = calculate_threshold_metrics(y_true, y_proba)
        
        # Check that all metric values are in valid range
        for _, row in result_df.iterrows():
            assert 0 <= row['accuracy'] <= 1
            assert 0 <= row['precision'] <= 1
            assert 0 <= row['recall'] <= 1
            assert 0 <= row['f1_score'] <= 1


class TestMetricsEdgeCases:
    """Test edge cases for metrics calculations."""
    
    def test_empty_predictions(self):
        """Test metrics with empty predictions."""
        y_true = np.array([])
        y_pred = np.array([])
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        
        # Should handle empty arrays gracefully
        assert 'accuracy' in metrics
    
    def test_single_class_predictions(self):
        """Test metrics with single class predictions."""
        y_true = np.array([0, 0, 0, 0])
        y_pred = np.array([0, 0, 0, 0])
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        
        assert metrics['accuracy'] == 1.0
    
    def test_perfect_predictions(self):
        """Test metrics with perfect predictions."""
        y_true = np.array([0, 1, 0, 1, 0, 1])
        y_pred = np.array([0, 1, 0, 1, 0, 1])
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        
        assert metrics['accuracy'] == 1.0
        assert metrics['precision'] == 1.0
        assert metrics['recall'] == 1.0
        assert metrics['f1_score'] == 1.0
    
    def test_worst_predictions(self):
        """Test metrics with completely wrong predictions."""
        y_true = np.array([0, 1, 0, 1, 0, 1])
        y_pred = np.array([1, 0, 1, 0, 1, 0])
        
        metrics = MetricsCalculator.calculate_basic_metrics(y_true, y_pred)
        
        assert metrics['accuracy'] == 0.0
