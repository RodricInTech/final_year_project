"""
Shared pytest fixtures for ACDS testing.
"""
import pytest
import numpy as np
import pandas as pd
import tempfile
import os
from pathlib import Path


@pytest.fixture
def sample_data():
    """Generate sample data for testing."""
    np.random.seed(42)
    X_train = np.random.rand(100, 10)
    y_train = np.random.randint(0, 2, 100)
    X_test = np.random.rand(20, 10)
    y_test = np.random.randint(0, 2, 20)
    return X_train, y_train, X_test, y_test


@pytest.fixture
def sample_dataframe():
    """Generate sample dataframe for testing."""
    np.random.seed(42)
    df = pd.DataFrame({
        'feature1': np.random.rand(100),
        'feature2': np.random.rand(100),
        'feature3': np.random.rand(100),
        'label': np.random.randint(0, 2, 100)
    })
    return df


@pytest.fixture
def sample_config():
    """Generate sample configuration for testing."""
    return {
        'model_params': {
            'random_forest': {'n_estimators': 10, 'random_state': 42},
            'decision_tree': {'random_state': 42},
            'knn': {'n_neighbors': 5},
            'isolation_forest': {'contamination': 0.1}
        },
        'preprocessing': {
            'test_size': 0.2,
            'random_state': 42
        }
    }


@pytest.fixture
def temp_directory():
    """Create a temporary directory for testing."""
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    # Cleanup after test
    import shutil
    shutil.rmtree(temp_dir, ignore_errors=True)


@pytest.fixture
def temp_csv_file(temp_directory):
    """Create a temporary CSV file for testing."""
    df = pd.DataFrame({
        'feature1': np.random.rand(50),
        'feature2': np.random.rand(50),
        'label': np.random.randint(0, 2, 50)
    })
    csv_path = os.path.join(temp_directory, 'test_data.csv')
    df.to_csv(csv_path, index=False)
    return csv_path


@pytest.fixture
def temp_yaml_file(temp_directory):
    """Create a temporary YAML file for testing."""
    yaml_path = os.path.join(temp_directory, 'test_config.yaml')
    with open(yaml_path, 'w') as f:
        f.write('test_param: test_value\n')
    return yaml_path


@pytest.fixture
def mock_model():
    """Create a mock model for testing."""
    from sklearn.ensemble import RandomForestClassifier
    np.random.seed(42)
    X_train = np.random.rand(50, 5)
    y_train = np.random.randint(0, 2, 50)
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X_train, y_train)
    return model


@pytest.fixture
def sample_attack_data():
    """Generate sample attack data for testing."""
    np.random.seed(42)
    return {
        'dos': np.random.rand(30, 10),
        'probe': np.random.rand(20, 10),
        'r2l': np.random.rand(15, 10),
        'u2r': np.random.rand(10, 10)
    }


@pytest.fixture
def sample_alert_data():
    """Generate sample alert data for testing."""
    return {
        'ip_address': '192.168.1.100',
        'threat_score': 0.85,
        'detection_type': 'anomaly',
        'timestamp': '2024-01-01T12:00:00',
        'features': [0.1, 0.2, 0.3, 0.4, 0.5]
    }


@pytest.fixture
def project_root():
    """Get the project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def data_directory(project_root):
    """Get the data directory path."""
    return project_root / 'data'


@pytest.fixture
def config_directory(project_root):
    """Get the config directory path."""
    return project_root / 'config'


@pytest.fixture
def results_directory(project_root):
    """Get the results directory path."""
    return project_root / 'results'
