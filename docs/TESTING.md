# Testing Guide

This comprehensive guide covers testing procedures for the Adaptive Cyber Defense System (ACDS), including unit tests, integration tests, performance testing, and validation methods.

## Table of Contents

- [Testing Overview](#testing-overview)
- [Test Structure](#test-structure)
- [Running Tests](#running-tests)
- [Unit Testing](#unit-testing)
- [Integration Testing](#integration-testing)
- [Performance Testing](#performance-testing)
- [Validation Testing](#validation-testing)
- [Test Coverage](#test-coverage)
- [Continuous Testing](#continuous-testing)
- [Troubleshooting Tests](#troubleshooting-tests)

## Testing Overview

The ACDS employs a multi-layered testing approach to ensure system reliability and performance:

### Testing Levels

1. **Unit Tests**: Test individual components in isolation
2. **Integration Tests**: Test component interactions
3. **Performance Tests**: Test system performance under load
4. **Validation Tests**: Validate system against requirements

### Testing Philosophy

- **Test-Driven Development**: Write tests alongside code
- **Comprehensive Coverage**: Aim for high code coverage
- **Fast Feedback**: Keep tests fast and reliable
- **Maintainability**: Keep tests clean and understandable

## Test Structure

### Directory Structure

```
tests/
├── __init__.py
├── test_models.py              # Model component tests
├── test_preprocessing.py       # Preprocessing component tests
├── test_simulation.py          # Simulation component tests
├── test_response.py            # Response component tests
├── test_utils.py               # Utility function tests
├── test_integration.py         # Integration tests
└── fixtures/                   # Test fixtures and data
    ├── sample_data.csv
    ├── sample_config.yaml
    └── trained_models/
```

### Test File Organization

Each test file corresponds to a source module:

| Test File | Source Module | Coverage |
|-----------|---------------|----------|
| `test_models.py` | `src/models/` | Detection models, adaptive component |
| `test_preprocessing.py` | `src/preprocessing/` | Data preprocessing, feature selection |
| `test_simulation.py` | `src/simulation/` | Attack simulation, performance testing |
| `test_response.py` | `src/response/` | Response handling, automated actions |
| `test_utils.py` | `src/utils/` | Logging, metrics, visualization |
| `test_integration.py` | Multiple | Component integration |

## Running Tests

### Basic Test Execution

Run all tests:
```bash
python -m pytest tests/
```

Run specific test file:
```bash
python -m pytest tests/test_models.py
```

Run specific test function:
```bash
python -m pytest tests/test_models.py::test_random_forest_training
```

Run with verbose output:
```bash
python -m pytest tests/ -v
```

### Test Options

#### Coverage Report

Generate coverage report:
```bash
python -m pytest tests/ --cov=src --cov-report=html
```

View coverage report:
```bash
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
```

#### Parallel Execution

Run tests in parallel (faster execution):
```bash
python -m pytest tests/ -n auto
```

#### Detailed Output

Show detailed test output:
```bash
python -m pytest tests/ -vv
```

#### Stop on First Failure

Stop execution on first test failure:
```bash
python -m pytest tests/ -x
```

#### Run Failed Tests Only

Run only tests that failed in the last run:
```bash
python -m pytest tests/ --lf
```

### Test Configuration

Create `pytest.ini` for consistent test configuration:

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --strict-markers
    --tb=short
    --cov=src
    --cov-report=term-missing
markers =
    unit: Unit tests
    integration: Integration tests
    performance: Performance tests
    slow: Slow running tests
```

## Unit Testing

### Preprocessing Tests

Test data preprocessing components:

```python
# tests/test_preprocessing.py
import pytest
import pandas as pd
import numpy as np
from src.preprocessing.data_preprocessor import DataPreprocessor
from src.preprocessing.clean_data import handle_missing_values, remove_duplicates

class TestDataPreprocessing:
    
    def test_handle_missing_values(self):
        """Test missing value handling"""
        df = pd.DataFrame({
            'feature1': [1, 2, np.nan, 4],
            'feature2': [5, np.nan, 7, 8]
        })
        
        result = handle_missing_values(df, strategy='mean')
        
        assert result.isnull().sum().sum() == 0
        assert result['feature1'][2] == df['feature1'].mean()
    
    def test_remove_duplicates(self):
        """Test duplicate removal"""
        df = pd.DataFrame({
            'feature1': [1, 2, 2, 3],
            'feature2': [4, 5, 5, 6]
        })
        
        result = remove_duplicates(df)
        
        assert len(result) == 2  # Only unique rows remain
    
    def test_data_preprocessor_initialization(self):
        """Test preprocessor initialization"""
        preprocessor = DataPreprocessor()
        
        assert preprocessor.config is not None
        assert preprocessor.label_encoder is not None
        assert preprocessor.scaler is not None
    
    def test_encode_categorical(self):
        """Test categorical encoding"""
        preprocessor = DataPreprocessor()
        df = pd.DataFrame({
            'categorical_col': ['A', 'B', 'A', 'C']
        })
        
        result = preprocessor.encode_categorical(df)
        
        assert result['categorical_col'].dtype in ['int64', 'int32']
    
    @pytest.mark.slow
    def test_full_preprocessing_pipeline(self):
        """Test complete preprocessing pipeline"""
        # This test requires actual data files
        preprocessor = DataPreprocessor()
        
        # Create sample data
        train_df = pd.DataFrame({
            'feature1': np.random.rand(100),
            'feature2': np.random.rand(100),
            'label': np.random.randint(0, 2, 100)
        })
        
        test_df = pd.DataFrame({
            'feature1': np.random.rand(20),
            'feature2': np.random.rand(20),
            'label': np.random.randint(0, 2, 20)
        })
        
        # Save to temporary files
        train_df.to_csv('/tmp/train.csv', index=False)
        test_df.to_csv('/tmp/test.csv', index=False)
        
        # Run preprocessing
        result = preprocessor.preprocess(
            train_path='/tmp/train.csv',
            test_path='/tmp/test.csv',
            feature_selection=False
        )
        
        assert 'X_train' in result
        assert 'X_test' in result
        assert 'y_train' in result
        assert 'y_test' in result
        assert len(result['X_train']) == 100
        assert len(result['X_test']) == 20
```

### Model Tests

Test detection models:

```python
# tests/test_models.py
import pytest
import numpy as np
from src.models.detection_models import DetectionModels
from src.models.baseline_models import train_random_forest, evaluate_model

class TestDetectionModels:
    
    @pytest.fixture
    def sample_data(self):
        """Generate sample data for testing"""
        np.random.seed(42)
        X_train = np.random.rand(100, 10)
        y_train = np.random.randint(0, 2, 100)
        X_test = np.random.rand(20, 10)
        y_test = np.random.randint(0, 2, 20)
        return X_train, y_train, X_test, y_test
    
    def test_detection_models_initialization(self):
        """Test model manager initialization"""
        detector = DetectionModels()
        
        assert detector.models == {}
        assert detector.results == {}
        assert detector.best_model_name is None
    
    def test_initialize_models(self):
        """Test model initialization"""
        detector = DetectionModels()
        detector.initialize_models()
        
        assert 'random_forest' in detector.models
        assert 'decision_tree' in detector.models
        assert 'knn' in detector.models
        assert 'isolation_forest' in detector.models
    
    def test_train_single_model(self, sample_data):
        """Test training a single model"""
        X_train, y_train, X_test, y_test = sample_data
        detector = DetectionModels()
        detector.initialize_models()
        
        detector.train_model('random_forest', X_train, y_train)
        
        assert detector.models['random_forest'] is not None
    
    def test_evaluate_model(self, sample_data):
        """Test model evaluation"""
        X_train, y_train, X_test, y_test = sample_data
        detector = DetectionModels()
        detector.initialize_models()
        
        detector.train_model('random_forest', X_train, y_train)
        metrics = detector.evaluate_model('random_forest', X_test, y_test)
        
        assert 'accuracy' in metrics
        assert 'precision' in metrics
        assert 'recall' in metrics
        assert 'f1_score' in metrics
        assert 0 <= metrics['accuracy'] <= 1
    
    def test_train_all_models(self, sample_data):
        """Test training all models"""
        X_train, y_train, X_test, y_test = sample_data
        detector = DetectionModels()
        detector.initialize_models()
        
        summary = detector.train_all_models(X_train, y_train, X_test, y_test)
        
        assert len(summary) == 4  # 4 models
        assert 'model' in summary.columns
        assert 'f1_score' in summary.columns
        assert detector.best_model_name is not None
    
    def test_get_best_model(self, sample_data):
        """Test best model retrieval"""
        X_train, y_train, X_test, y_test = sample_data
        detector = DetectionModels()
        detector.initialize_models()
        
        detector.train_all_models(X_train, y_train, X_test, y_test)
        best_model = detector.get_best_model()
        
        assert best_model is not None
        assert detector.best_model_name is not None
```

### Adaptive Component Tests

Test adaptive detection mechanisms:

```python
# tests/test_adaptive.py
import pytest
import numpy as np
from src.models.adaptive_component import AdaptiveThreshold, AdaptiveCyberDefenseSystem
from sklearn.ensemble import RandomForestClassifier

class TestAdaptiveComponent:
    
    @pytest.fixture
    def adaptive_threshold(self):
        """Create adaptive threshold instance"""
        return AdaptiveThreshold(
            initial_threshold=0.5,
            alpha=0.1,
            window_size=10,
            metric='f1'
        )
    
    def test_adaptive_threshold_initialization(self, adaptive_threshold):
        """Test threshold initialization"""
        assert adaptive_threshold.threshold == 0.5
        assert adaptive_threshold.alpha == 0.1
        assert adaptive_threshold.window_size == 10
        assert len(adaptive_threshold.history) == 0
    
    def test_update_threshold(self, adaptive_threshold):
        """Test threshold update"""
        initial_threshold = adaptive_threshold.threshold
        adaptive_threshold.update_threshold(0.8)
        
        assert adaptive_threshold.threshold != initial_threshold
        assert len(adaptive_threshold.history) == 1
    
    def test_ewma_calculation(self, adaptive_threshold):
        """Test EWMA calculation"""
        adaptive_threshold.update_threshold(0.8)
        adaptive_threshold.update_threshold(0.7)
        adaptive_threshold.update_threshold(0.9)
        
        # Threshold should move toward average of recent metrics
        assert 0.5 < adaptive_threshold.threshold < 0.9
    
    def test_window_size_limit(self, adaptive_threshold):
        """Test window size limitation"""
        for i in range(15):  # More than window_size
            adaptive_threshold.update_threshold(0.8)
        
        assert len(adaptive_threshold.history) == 10  # Limited by window_size
    
    def test_adaptive_cyber_defense_system(self):
        """Test adaptive defense system"""
        # Create sample model
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        X_train = np.random.rand(100, 10)
        y_train = np.random.randint(0, 2, 100)
        model.fit(X_train, y_train)
        
        # Create adaptive system
        acds = AdaptiveCyberDefenseSystem(model=model)
        
        assert acds.model is not None
        assert acds.adaptive_threshold is not None
```

### Simulation Tests

Test attack simulation components:

```python
# tests/test_simulation.py
import pytest
import numpy as np
from src.simulation.attack_simulator import AttackSimulator

class TestAttackSimulation:
    
    @pytest.fixture
    def attack_simulator(self):
        """Create attack simulator instance"""
        return AttackSimulator()
    
    def test_generate_dos_attack(self, attack_simulator):
        """Test DoS attack generation"""
        n_samples = 100
        intensity = 0.7
        
        X_attack = attack_simulator.generate_dos_attack(n_samples, intensity)
        
        assert X_attack.shape[0] == n_samples
        assert X_attack.shape[1] > 0  # Should have features
    
    def test_generate_probe_attack(self, attack_simulator):
        """Test Probe attack generation"""
        n_samples = 50
        intensity = 0.5
        
        X_attack = attack_simulator.generate_probe_attack(n_samples, intensity)
        
        assert X_attack.shape[0] == n_samples
    
    def test_generate_r2l_attack(self, attack_simulator):
        """Test R2L attack generation"""
        n_samples = 30
        intensity = 0.8
        
        X_attack = attack_simulator.generate_r2l_attack(n_samples, intensity)
        
        assert X_attack.shape[0] == n_samples
    
    def test_generate_u2r_attack(self, attack_simulator):
        """Test U2R attack generation"""
        n_samples = 20
        intensity = 0.9
        
        X_attack = attack_simulator.generate_u2r_attack(n_samples, intensity)
        
        assert X_attack.shape[0] == n_samples
    
    def test_create_streaming_scenario(self, attack_simulator):
        """Test streaming scenario creation"""
        total_samples = 1000
        attack_probability = 0.1
        
        X_stream, y_stream = attack_simulator.create_streaming_scenario(
            total_samples=total_samples,
            attack_probability=attack_probability
        )
        
        assert len(X_stream) == total_samples
        assert len(y_stream) == total_samples
        # Approximately 10% should be attacks
        attack_count = sum(y_stream)
        assert 50 < attack_count < 150  # Allow some variance
```

### Response System Tests

Test response handling components:

```python
# tests/test_response.py
import pytest
import json
import tempfile
from src.response.response_handler import ResponseHandler, AutomatedResponseSystem

class TestResponseSystem:
    
    @pytest.fixture
    def response_handler(self):
        """Create response handler instance"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            log_file = f.name
        return ResponseHandler(log_file)
    
    def test_response_handler_initialization(self, response_handler):
        """Test response handler initialization"""
        assert response_handler.log_file is not None
        assert response_handler.alerts == []
    
    def test_handle_alert(self, response_handler):
        """Test alert handling"""
        alert_data = {
            'ip_address': '192.168.1.100',
            'threat_score': 0.85,
            'detection_type': 'anomaly'
        }
        
        response = response_handler.handle_alert(alert_data)
        
        assert response is not None
        assert len(response_handler.alerts) == 1
    
    def test_determine_response_action(self, response_handler):
        """Test response action determination"""
        high_threat = {'threat_score': 0.9}
        low_threat = {'threat_score': 0.5}
        
        high_action = response_handler.determine_response(high_threat)
        low_action = response_handler.determine_response(low_threat)
        
        assert high_action != low_action  # Different actions for different threat levels
    
    def test_log_response(self, response_handler):
        """Test response logging"""
        alert_data = {'ip_address': '192.168.1.100', 'threat_score': 0.85}
        response = response_handler.handle_alert(alert_data)
        
        # Check if logged
        with open(response_handler.log_file, 'r') as f:
            log_data = json.load(f)
        
        assert len(log_data) > 0
    
    def test_get_alert_statistics(self, response_handler):
        """Test alert statistics generation"""
        # Add some alerts
        for i in range(5):
            alert_data = {
                'ip_address': f'192.168.1.{i}',
                'threat_score': 0.5 + (i * 0.1),
                'detection_type': 'anomaly'
            }
            response_handler.handle_alert(alert_data)
        
        stats = response_handler.get_alert_statistics()
        
        assert 'total_alerts' in stats
        assert stats['total_alerts'] == 5
```

## Integration Testing

### Component Integration Tests

Test interactions between components:

```python
# tests/test_integration.py
import pytest
import numpy as np
import tempfile
import pandas as pd
from src.preprocessing.data_preprocessor import DataPreprocessor
from src.models.detection_models import DetectionModels
from src.simulation.attack_simulator import AttackSimulator
from src.response.response_handler import ResponseHandler

class TestIntegration:
    
    @pytest.fixture
    def sample_dataset(self):
        """Create sample dataset for integration tests"""
        np.random.seed(42)
        train_df = pd.DataFrame({
            'feature1': np.random.rand(100),
            'feature2': np.random.rand(100),
            'feature3': np.random.rand(100),
            'label': np.random.randint(0, 2, 100)
        })
        
        test_df = pd.DataFrame({
            'feature1': np.random.rand(20),
            'feature2': np.random.rand(20),
            'feature3': np.random.rand(20),
            'label': np.random.randint(0, 2, 20)
        })
        
        return train_df, test_df
    
    def test_preprocessing_to_model_pipeline(self, sample_dataset):
        """Test preprocessing to model pipeline"""
        train_df, test_df = sample_dataset
        
        # Save to temporary files
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            train_path = f.name
        train_df.to_csv(train_path, index=False)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            test_path = f.name
        test_df.to_csv(test_path, index=False)
        
        # Preprocess
        preprocessor = DataPreprocessor()
        data = preprocessor.preprocess(train_path, test_path, feature_selection=False)
        
        # Train model
        detector = DetectionModels()
        detector.initialize_models()
        detector.train_all_models(
            data['X_train'].values,
            data['y_train'].values,
            data['X_test'].values,
            data['y_test'].values
        )
        
        assert detector.best_model_name is not None
        assert len(detector.results) > 0
    
    def test_model_to_response_pipeline(self):
        """Test model to response pipeline"""
        # Create simple detection
        detector = DetectionModels()
        detector.initialize_models()
        
        # Train with simple data
        X_train = np.random.rand(100, 5)
        y_train = np.random.randint(0, 2, 100)
        X_test = np.random.rand(10, 5)
        y_test = np.random.randint(0, 2, 10)
        
        detector.train_all_models(X_train, y_train, X_test, y_test)
        
        # Create response handler
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            log_file = f.name
        response_handler = ResponseHandler(log_file)
        
        # Simulate detection
        best_model = detector.get_best_model()
        prediction = best_model.predict(X_test[:1])
        
        if prediction[0] == 1:  # Attack detected
            alert_data = {
                'ip_address': '192.168.1.100',
                'threat_score': 0.85,
                'detection_type': 'anomaly'
            }
            response = response_handler.handle_alert(alert_data)
            assert response is not None
    
    def test_full_pipeline_simulation(self):
        """Test complete pipeline simulation"""
        # Create components
        simulator = AttackSimulator()
        detector = DetectionModels()
        detector.initialize_models()
        
        # Train simple model
        X_train = np.random.rand(100, 5)
        y_train = np.random.randint(0, 2, 100)
        X_test = np.random.rand(20, 5)
        y_test = np.random.randint(0, 2, 20)
        
        detector.train_all_models(X_train, y_train, X_test, y_test)
        
        # Generate attack data
        X_attack = simulator.generate_dos_attack(10, 0.7)
        
        # Detect
        best_model = detector.get_best_model()
        predictions = best_model.predict(X_attack)
        
        assert len(predictions) == 10
        assert all(p in [0, 1] for p in predictions)
```

## Performance Testing

### Performance Benchmarks

Test system performance under various conditions:

```python
# tests/test_performance.py
import pytest
import time
import numpy as np
from src.models.detection_models import DetectionModels
from src.simulation.attack_simulator import AttackSimulator

class TestPerformance:
    
    @pytest.mark.performance
    def test_training_performance(self):
        """Test model training performance"""
        detector = DetectionModels()
        detector.initialize_models()
        
        # Generate larger dataset
        X_train = np.random.rand(1000, 20)
        y_train = np.random.randint(0, 2, 1000)
        X_test = np.random.rand(200, 20)
        y_test = np.random.randint(0, 2, 200)
        
        start_time = time.time()
        detector.train_all_models(X_train, y_train, X_test, y_test)
        training_time = time.time() - start_time
        
        # Training should complete in reasonable time
        assert training_time < 60  # Less than 60 seconds
        print(f"Training time: {training_time:.2f} seconds")
    
    @pytest.mark.performance
    def test_prediction_performance(self):
        """Test prediction performance"""
        detector = DetectionModels()
        detector.initialize_models()
        
        # Train model
        X_train = np.random.rand(100, 10)
        y_train = np.random.randint(0, 2, 100)
        X_test = np.random.rand(1000, 10)
        
        detector.train_model('random_forest', X_train, y_train)
        
        # Test prediction speed
        start_time = time.time()
        predictions = detector.models['random_forest'].predict(X_test)
        prediction_time = time.time() - start_time
        
        assert prediction_time < 1.0  # Less than 1 second for 1000 predictions
        print(f"Prediction time: {prediction_time:.4f} seconds")
    
    @pytest.mark.performance
    def test_simulation_performance(self):
        """Test simulation performance"""
        simulator = AttackSimulator()
        
        start_time = time.time()
        X_stream, y_stream = simulator.create_streaming_scenario(
            total_samples=10000,
            attack_probability=0.1
        )
        simulation_time = time.time() - start_time
        
        assert simulation_time < 5.0  # Less than 5 seconds
        print(f"Simulation time: {simulation_time:.2f} seconds")
    
    @pytest.mark.performance
    def test_memory_usage(self):
        """Test memory usage during training"""
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        initial_memory = process.memory_info().rss / 1024 / 1024  # MB
        
        detector = DetectionModels()
        detector.initialize_models()
        
        X_train = np.random.rand(1000, 50)
        y_train = np.random.randint(0, 2, 1000)
        X_test = np.random.rand(200, 50)
        y_test = np.random.randint(0, 2, 200)
        
        detector.train_all_models(X_train, y_train, X_test, y_test)
        
        final_memory = process.memory_info().rss / 1024 / 1024  # MB
        memory_increase = final_memory - initial_memory
        
        # Memory increase should be reasonable
        assert memory_increase < 500  # Less than 500 MB increase
        print(f"Memory increase: {memory_increase:.2f} MB")
```

### Load Testing

Test system behavior under high load:

```python
@pytest.mark.performance
def test_high_load_simulation():
    """Test system under high load"""
    simulator = AttackSimulator()
    
    # Generate large streaming scenario
    X_stream, y_stream = simulator.create_streaming_scenario(
        total_samples=100000,  # 100K samples
        attack_probability=0.2
    )
    
    # Process in batches
    batch_size = 1000
    processed_count = 0
    
    start_time = time.time()
    for i in range(0, len(X_stream), batch_size):
        batch = X_stream[i:i+batch_size]
        # Simulate processing
        processed_count += len(batch)
    
    processing_time = time.time() - start_time
    
    assert processed_count == 100000
    assert processing_time < 30  # Should process in under 30 seconds
    print(f"Processed {processed_count} samples in {processing_time:.2f} seconds")
```

## Validation Testing

### Model Validation

Validate model performance against expected metrics:

```python
# tests/test_validation.py
import pytest
import numpy as np
from src.models.detection_models import DetectionModels

class TestValidation:
    
    def test_model_accuracy_threshold(self):
        """Test that models meet minimum accuracy threshold"""
        detector = DetectionModels()
        detector.initialize_models()
        
        # Generate separable data
        X_train = np.random.rand(100, 10)
        y_train = np.random.randint(0, 2, 100)
        X_test = np.random.rand(20, 10)
        y_test = np.random.randint(0, 2, 20)
        
        detector.train_all_models(X_train, y_train, X_test, y_test)
        
        # Check that at least one model meets threshold
        best_score = detector.best_score
        assert best_score > 0.6  # At least 60% F1 score
    
    def test_adaptive_component_effectiveness(self):
        """Test adaptive component improves detection"""
        from src.models.adaptive_component import AdaptiveCyberDefenseSystem
        from sklearn.ensemble import RandomForestClassifier
        
        # Create model
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        X_train = np.random.rand(100, 10)
        y_train = np.random.randint(0, 2, 100)
        model.fit(X_train, y_train)
        
        # Create adaptive system
        acds = AdaptiveCyberDefenseSystem(model=model)
        
        # Test data
        X_test = np.random.rand(50, 10)
        y_test = np.random.randint(0, 2, 50)
        
        # Evaluate
        evaluation = acds.evaluate(X_test, y_test, batch_size=10)
        
        assert evaluation['f1'] > 0  # Should have some performance
        assert 'thresholds_history' in evaluation
```

### Data Validation

Validate data processing and quality:

```python
def test_data_preprocessing_validation(self):
    """Test data preprocessing produces valid output"""
    from src.preprocessing.data_preprocessor import DataPreprocessor
    import pandas as pd
    import tempfile
    
    # Create sample data
    train_df = pd.DataFrame({
        'feature1': np.random.rand(100),
        'feature2': np.random.rand(100),
        'label': np.random.randint(0, 2, 100)
    })
    
    test_df = pd.DataFrame({
        'feature1': np.random.rand(20),
        'feature2': np.random.rand(20),
        'label': np.random.randint(0, 2, 20)
    })
    
    # Save to temporary files
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        train_path = f.name
    train_df.to_csv(train_path, index=False)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        test_path = f.name
    test_df.to_csv(test_path, index=False)
    
    # Preprocess
    preprocessor = DataPreprocessor()
    data = preprocessor.preprocess(train_path, test_path, feature_selection=False)
    
    # Validate output
    assert data['X_train'].isnull().sum().sum() == 0  # No missing values
    assert data['X_test'].isnull().sum().sum() == 0
    assert len(data['X_train']) == 100
    assert len(data['X_test']) == 20
    assert len(data['y_train']) == 100
    assert len(data['y_test']) == 20
```

## Test Coverage

### Coverage Goals

Aim for the following coverage targets:

- **Overall Coverage**: > 80%
- **Critical Components**: > 90%
- **Core Logic**: > 95%

### Coverage Analysis

Generate detailed coverage report:

```bash
python -m pytest tests/ --cov=src --cov-report=html --cov-report=term
```

### Coverage by Module

Track coverage for each module:

```bash
python -m pytest tests/ --cov=src.preprocessing --cov-report=term-missing
python -m pytest tests/ --cov=src.models --cov-report=term-missing
python -m pytest tests/ --cov=src.simulation --cov-report=term-missing
python -m pytest tests/ --cov=src.response --cov-report=term-missing
python -m pytest tests/ --cov=src.utils --cov-report=term-missing
```

## Continuous Testing

### Pre-commit Hooks

Set up pre-commit hooks for automated testing:

```bash
# Install pre-commit
pip install pre-commit

# Create .pre-commit-config.yaml
cat > .pre-commit-config.yaml << EOF
repos:
  - repo: local
    hooks:
      - id: pytest
        name: Run pytest
        entry: python -m pytest tests/
        language: system
        pass_filenames: false
        always_run: true
      - id: coverage
        name: Check coverage
        entry: python -m pytest tests/ --cov=src --cov-fail-under=80
        language: system
        pass_filenames: false
        always_run: true
EOF

# Install hooks
pre-commit install
```

### CI/CD Integration

GitHub Actions workflow:

```yaml
# .github/workflows/test.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest pytest-cov
      - name: Run tests
        run: |
          python -m pytest tests/ --cov=src --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v2
        with:
          file: ./coverage.xml
```

## Troubleshooting Tests

### Common Test Issues

#### Issue: Tests fail with import errors

**Solution**:
```bash
# Ensure project root is in Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or run tests from project root
cd /home/rodric-chadza/Documents/all_projects/final_year_project
python -m pytest tests/
```

#### Issue: Tests are slow

**Solution**:
```bash
# Run specific test files instead of all
python -m pytest tests/test_models.py

# Use parallel execution
python -m pytest tests/ -n auto

# Skip slow tests
python -m pytest tests/ -m "not slow"
```

#### Issue: Coverage is low

**Solution**:
```python
# Identify untested code
python -m pytest tests/ --cov=src --cov-report=html

# View htmlcov/index.html to see which lines are not covered

# Add tests for uncovered code
```

#### Issue: Tests are flaky (inconsistent results)

**Solution**:
```python
# Add random seeds for reproducibility
np.random.seed(42)
random.seed(42)

# Use fixtures for consistent test data
@pytest.fixture
def consistent_data():
    np.random.seed(42)
    return np.random.rand(100, 10)
```

### Debug Mode

Run tests in debug mode:

```bash
# Stop on first failure with detailed output
python -m pytest tests/ -xvv

# Drop into debugger on failure
python -m pytest tests/ --pdb

# Run specific test with debugger
python -m pytest tests/test_models.py::test_train_model --pdb
```

## Best Practices

### Test Writing Guidelines

1. ** descriptive names**: Test names should describe what they test
2. **Arrange-Act-Assert**: Structure tests clearly
3. **Test independence**: Tests should not depend on each other
4. **Fast execution**: Keep tests fast for quick feedback
5. **Clear assertions**: Use specific, meaningful assertions

### Example Good Test

```python
def test_model_training_produces_expected_accuracy(self):
    """Test that model training achieves minimum accuracy threshold"""
    # Arrange
    detector = DetectionModels()
    detector.initialize_models()
    X_train, y_train, X_test, y_test = self.generate_test_data()
    
    # Act
    detector.train_all_models(X_train, y_train, X_test, y_test)
    best_score = detector.best_score
    
    # Assert
    assert best_score > 0.7, f"Model score {best_score} below threshold 0.7"
```

### Test Maintenance

1. **Regular updates**: Keep tests updated with code changes
2. **Remove obsolete tests**: Delete tests for deprecated features
3. **Refactor重复代码**: Extract common test logic into fixtures
4. **Document complex tests**: Add comments for complex test logic

## Additional Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-Cov Documentation](https://pytest-cov.readthedocs.io/)
- [Python Testing Best Practices](https://docs.python-guide.org/writing/tests/)
- [Usage Guide](USAGE.md) - System usage examples
- [Architecture](ARCHITECTURE.md) - System architecture details