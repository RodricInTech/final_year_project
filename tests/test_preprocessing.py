"""
Tests for preprocessing module.
"""
import pytest
import pandas as pd
import numpy as np
import tempfile
import yaml
import os
from pathlib import Path
from unittest.mock import patch, MagicMock
import sys

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.preprocessing.data_preprocessor import DataPreprocessor
from src.preprocessing.clean_data import (
    load_data,
    handle_missing_values,
    remove_duplicates,
    normalize_data,
    save_processed_data,
)
from src.preprocessing.feature_selection import select_features, get_feature_importance
from src.preprocessing.normalize_data import normalize_features


class TestDataPreprocessor:
    """Test DataPreprocessor class."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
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
    def data_preprocessor(self, mock_config):
        """Create DataPreprocessor instance with mock config."""
        return DataPreprocessor(config_path=mock_config)
    
    @pytest.fixture
    def sample_train_csv(self, temp_directory):
        """Create sample training CSV file."""
        df = pd.DataFrame({
            'feature1': [1, 2, 3, 4, 5],
            'feature2': [10, 20, 30, 40, 50],
            'category': ['A', 'B', 'A', 'C', 'B'],
            'label': [0, 1, 0, 1, 0]
        })
        csv_path = os.path.join(temp_directory, 'train.csv')
        df.to_csv(csv_path, index=False)
        return csv_path
    
    @pytest.fixture
    def sample_test_csv(self, temp_directory):
        """Create sample test CSV file."""
        df = pd.DataFrame({
            'feature1': [6, 7],
            'feature2': [60, 70],
            'category': ['A', 'C'],
            'label': [1, 0]
        })
        csv_path = os.path.join(temp_directory, 'test.csv')
        df.to_csv(csv_path, index=False)
        return csv_path
    
    def test_data_preprocessor_initialization(self, data_preprocessor):
        """Test DataPreprocessor initialization."""
        assert data_preprocessor.config is not None
        assert data_preprocessor.label_encoder is not None
        assert data_preprocessor.scaler is not None
        assert data_preprocessor.processed_data_path.exists()
    
    def test_load_and_clean(self, data_preprocessor, sample_train_csv, sample_test_csv):
        """Test loading and cleaning data."""
        train_df, test_df = data_preprocessor.load_and_clean(sample_train_csv, sample_test_csv)
        
        assert isinstance(train_df, pd.DataFrame)
        assert isinstance(test_df, pd.DataFrame)
        assert len(train_df) == 5
        assert len(test_df) == 2
        assert not train_df.isnull().any().any()
        assert not test_df.isnull().any().any()
    
    def test_encode_categorical(self, data_preprocessor):
        """Test categorical encoding."""
        df = pd.DataFrame({
            'category': ['A', 'B', 'A', 'C', 'B'],
            'numeric': [1, 2, 3, 4, 5]
        })
        
        result = data_preprocessor.encode_categorical(df)
        
        assert result['category'].dtype in ['int64', 'int32']
        assert result['numeric'].dtype in ['int64', 'float64']
    
    def test_preprocess_full_pipeline(self, data_preprocessor, sample_train_csv, sample_test_csv):
        """Test full preprocessing pipeline."""
        result = data_preprocessor.preprocess(
            sample_train_csv,
            sample_test_csv,
            feature_selection=False
        )
        
        assert 'X_train' in result
        assert 'X_test' in result
        assert 'y_train' in result
        assert 'y_test' in result
        assert isinstance(result['X_train'], pd.DataFrame)
        assert isinstance(result['X_test'], pd.DataFrame)
        assert len(result['X_train']) == 5
        assert len(result['X_test']) == 2
    
    def test_preprocess_with_feature_selection(self, data_preprocessor, sample_train_csv, sample_test_csv):
        """Test preprocessing with feature selection."""
        result = data_preprocessor.preprocess(
            sample_train_csv,
            sample_test_csv,
            feature_selection=True,
            n_features=2
        )
        
        assert result['X_train'].shape[1] == 2
        assert result['X_test'].shape[1] == 2
    
    def test_save_processed(self, data_preprocessor, sample_data):
        """Test saving processed data."""
        X_train, y_train, X_test, y_test = sample_data
        
        data = {
            'X_train': pd.DataFrame(X_train),
            'X_test': pd.DataFrame(X_test),
            'y_train': pd.Series(y_train),
            'y_test': pd.Series(y_test)
        }
        
        data_preprocessor.save_processed(data, prefix='test')
        
        assert (data_preprocessor.processed_data_path / 'test_X_train.csv').exists()
        assert (data_preprocessor.processed_data_path / 'test_X_test.csv').exists()
        assert (data_preprocessor.processed_data_path / 'test_y_train.csv').exists()
        assert (data_preprocessor.processed_data_path / 'test_y_test.csv').exists()


class TestCleanData:
    """Test clean_data functions."""
    
    @pytest.fixture
    def mock_config(self, temp_directory):
        """Create a mock configuration file for testing."""
        config_data = {
            'paths': {
                'raw_data': temp_directory,
                'processed_data': temp_directory,
                'models': temp_directory
            }
        }
        
        config_path = os.path.join(temp_directory, 'params.yaml')
        with open(config_path, 'w') as f:
            yaml.dump(config_data, f)
        return config_path
    
    def test_handle_missing_values_numeric(self):
        """Test handling missing values in numeric columns."""
        df = pd.DataFrame({
            'feature1': [1, 2, np.nan, 4],
            'feature2': [5, np.nan, 7, 8]
        })
        
        result = handle_missing_values(df)
        
        assert result.isnull().sum().sum() == 0
        assert result['feature1'][2] == df['feature1'].median()
    
    def test_handle_missing_values_categorical(self):
        """Test handling missing values in categorical columns."""
        df = pd.DataFrame({
            'category': ['A', 'B', None, 'A'],
            'numeric': [1, 2, 3, 4]
        })
        
        result = handle_missing_values(df)
        
        assert result.isnull().sum().sum() == 0
        assert result['category'][2] == 'A'  # Mode
    
    def test_handle_missing_values_drop_columns(self):
        """Test dropping columns with too many missing values."""
        df = pd.DataFrame({
            'good_col': [1, 2, 3, 4],
            'bad_col': [1, np.nan, np.nan, np.nan]  # 75% missing
        })
        
        result = handle_missing_values(df)
        
        assert 'bad_col' not in result.columns
        assert 'good_col' in result.columns
    
    def test_remove_duplicates(self):
        """Test removing duplicate rows."""
        df = pd.DataFrame({
            'feature1': [1, 2, 2, 3],
            'feature2': [4, 5, 5, 6]
        })
        
        result = remove_duplicates(df)
        
        assert len(result) == 2  # Only unique rows remain
        assert list(result['feature1']) == [1, 2, 3]
    
    def test_normalize_data_standard(self):
        """Test standard normalization."""
        df = pd.DataFrame({
            'feature1': [1, 2, 3, 4, 5],
            'feature2': [10, 20, 30, 40, 50]
        })
        
        result = normalize_data(df, method='standard')
        
        # Check that values are normalized (approximately mean=0, std=1)
        assert abs(result['feature1'].mean()) < 0.1
        assert abs(result['feature1'].std() - 1.0) < 0.1
    
    def test_normalize_data_minmax(self):
        """Test min-max normalization."""
        df = pd.DataFrame({
            'feature1': [1, 2, 3, 4, 5],
            'feature2': [10, 20, 30, 40, 50]
        })
        
        result = normalize_data(df, method='minmax')
        
        # Check that values are in [0, 1] range
        assert result['feature1'].min() >= 0
        assert result['feature1'].max() <= 1
        assert result['feature2'].min() >= 0
        assert result['feature2'].max() <= 1
    
    def test_normalize_data_invalid_method(self):
        """Test normalization with invalid method."""
        df = pd.DataFrame({'feature1': [1, 2, 3]})
        
        with pytest.raises(ValueError, match="Normalization method must be"):
            normalize_data(df, method='invalid')
    
    def test_save_processed_data(self, temp_directory):
        """Test saving processed data."""
        with patch('src.preprocessing.clean_data.PROCESSED_DATA_PATH', Path(temp_directory)):
            df = pd.DataFrame({'feature1': [1, 2, 3], 'label': [0, 1, 0]})
            save_processed_data(df, 'test_dataset')
            
            output_path = Path(temp_directory) / 'test_dataset_processed.csv'
            assert output_path.exists()
            
            # Verify content
            loaded_df = pd.read_csv(output_path)
            assert len(loaded_df) == 3


class TestFeatureSelection:
    """Test feature selection functions."""
    
    def test_select_features_mutual_info(self, sample_dataframe):
        """Test feature selection using mutual information."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        X_test = X_train.iloc[:20, :]
        
        X_train_selected, X_test_selected = select_features(
            X_train, y_train, X_test, n_features=2, method='mutual_info'
        )
        
        assert X_train_selected.shape[1] == 2
        assert X_test_selected.shape[1] == 2
    
    def test_select_features_f_classif(self, sample_dataframe):
        """Test feature selection using F-classification."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        X_test = X_train.iloc[:20, :]
        
        X_train_selected, X_test_selected = select_features(
            X_train, y_train, X_test, n_features=2, method='f_classif'
        )
        
        assert X_train_selected.shape[1] == 2
        assert X_test_selected.shape[1] == 2
    
    def test_select_features_random_forest(self, sample_dataframe):
        """Test feature selection using random forest importance."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        X_test = X_train.iloc[:20, :]
        
        X_train_selected, X_test_selected = select_features(
            X_train, y_train, X_test, n_features=2, method='random_forest'
        )
        
        assert X_train_selected.shape[1] == 2
        assert X_test_selected.shape[1] == 2
    
    def test_select_features_invalid_method(self, sample_dataframe):
        """Test feature selection with invalid method."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        X_test = X_train.iloc[:20, :]
        
        with pytest.raises(ValueError, match="Unknown feature selection method"):
            select_features(X_train, y_train, X_test, n_features=2, method='invalid')
    
    def test_select_features_n_features_greater_than_available(self, sample_dataframe):
        """Test when n_features is greater than available features."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        X_test = X_train.iloc[:20, :]
        
        X_train_selected, X_test_selected = select_features(
            X_train, y_train, X_test, n_features=100, method='mutual_info'
        )
        
        # Should return all features
        assert X_train_selected.shape[1] == X_train.shape[1]
        assert X_test_selected.shape[1] == X_test.shape[1]
    
    def test_get_feature_importance_random_forest(self, sample_dataframe):
        """Test getting feature importance using random forest."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        
        importances = get_feature_importance(X_train, y_train, method='random_forest')
        
        assert isinstance(importances, pd.Series)
        assert len(importances) == X_train.shape[1]
        assert importances.is_sorted(ascending=False)
    
    def test_get_feature_importance_mutual_info(self, sample_dataframe):
        """Test getting feature importance using mutual information."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        
        importances = get_feature_importance(X_train, y_train, method='mutual_info')
        
        assert isinstance(importances, pd.Series)
        assert len(importances) == X_train.shape[1]
    
    def test_get_feature_importance_f_classif(self, sample_dataframe):
        """Test getting feature importance using F-classification."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        
        importances = get_feature_importance(X_train, y_train, method='f_classif')
        
        assert isinstance(importances, pd.Series)
        assert len(importances) == X_train.shape[1]
    
    def test_get_feature_importance_invalid_method(self, sample_dataframe):
        """Test getting feature importance with invalid method."""
        df = sample_dataframe
        X_train = df.drop('label', axis=1)
        y_train = df['label']
        
        with pytest.raises(ValueError, match="Unknown method"):
            get_feature_importance(X_train, y_train, method='invalid')


class TestNormalizeData:
    """Test normalize_data module."""
    
    def test_normalize_features_standard(self, sample_data):
        """Test standard normalization of features."""
        X_train, y_train, X_test, y_test = sample_data
        
        X_train_norm, X_test_norm = normalize_features(
            pd.DataFrame(X_train),
            pd.DataFrame(X_test),
            method='standard'
        )
        
        # Check that values are normalized
        assert abs(X_train_norm.mean().mean()) < 0.5
        assert X_train_norm.shape == X_train_norm.shape
    
    def test_normalize_features_minmax(self, sample_data):
        """Test min-max normalization of features."""
        X_train, y_train, X_test, y_test = sample_data
        
        X_train_norm, X_test_norm = normalize_features(
            pd.DataFrame(X_train),
            pd.DataFrame(X_test),
            method='minmax'
        )
        
        # Check that values are in [0, 1] range
        assert X_train_norm.min().min() >= 0
        assert X_train_norm.max().max() <= 1
        assert X_test_norm.min().min() >= 0
        assert X_test_norm.max().max() <= 1
    
    def test_normalize_features_invalid_method(self, sample_data):
        """Test normalization with invalid method."""
        X_train, y_train, X_test, y_test = sample_data
        
        with pytest.raises(ValueError):
            normalize_features(
                pd.DataFrame(X_train),
                pd.DataFrame(X_test),
                method='invalid'
            )
