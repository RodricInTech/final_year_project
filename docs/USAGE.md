# Usage Guide

This comprehensive guide covers how to use the Adaptive Cyber Defense System (ACDS), including command-line options, execution modes, and practical examples.

## Table of Contents

- [Basic Usage](#basic-usage)
- [Execution Modes](#execution-modes)
- [Command-Line Options](#command-line-options)
- [Practical Examples](#practical-examples)
- [Advanced Usage](#advanced-usage)
- [Integration Examples](#integration-examples)
- [Troubleshooting](#troubleshooting)

## Basic Usage

### Quick Start

The simplest way to run the complete ACDS pipeline:

```bash
python main.py --mode all
```

This will:
1. Preprocess the data
2. Train all models
3. Test against attack scenarios
4. Run adaptive simulation
5. Generate visualizations and reports

### Verbose Output

For detailed logging during execution:

```bash
python main.py --mode all --verbose
```

### Custom Configuration

Use a custom configuration file:

```bash
python main.py --mode all --config config/params.dev.yaml
```

## Execution Modes

The ACDS supports four execution modes, each designed for specific use cases.

### 1. Train Mode

**Purpose**: Train and evaluate detection models on datasets.

**Use Cases**:
- Initial model training
- Model retraining with new data
- Performance benchmarking
- Model comparison

**Basic Usage**:
```bash
python main.py --mode train
```

**What Happens**:
1. Loads and preprocesses training/test data
2. Initializes all configured models
3. Trains each model on training data
4. Evaluates each model on test data
5. Saves trained models to disk
6. Generates performance comparison report
7. Creates visualization plots

**Output Files**:
- `results/models/*.pkl` - Trained model files
- `results/reports/model_comparison.csv` - Model performance comparison
- `results/plots/model_comparison.png` - Performance visualization
- `results/plots/confusion_matrices.png` - Confusion matrices

**Train Mode Examples**:

```bash
# Basic training
python main.py --mode train

# Training with verbose output
python main.py --mode train --verbose

# Training with custom configuration
python main.py --mode train --config config/params.prod.yaml

# Training with specific dataset
# (Update config/params.yaml to point to specific dataset)
python main.py --mode train
```

### 2. Test Mode

**Purpose**: Test trained models against various attack scenarios.

**Use Cases**:
- Validate model performance
- Test against specific attack types
- Generate detection rate statistics
- Model validation before deployment

**Basic Usage**:
```bash
python main.py --mode test
```

**What Happens**:
1. Loads trained models from disk
2. Preprocesses test data
3. Generates synthetic attack scenarios
4. Tests each model against attack types
5. Calculates detection rates
6. Logs performance metrics

**Attack Scenarios Tested**:
- **DoS** (Denial of Service): 200 samples, 70% intensity
- **Probe** (Reconnaissance): 150 samples, 60% intensity
- **R2L** (Remote to Local): 100 samples, 80% intensity
- **U2R** (User to Root): 50 samples, 90% intensity

**Test Mode Examples**:

```bash
# Basic testing
python main.py --mode test

# Testing with verbose output
python main.py --mode test --verbose

# Testing specific attack types
# (Modify test scenarios in main.py or use custom config)
python main.py --mode test --config config/params.test.yaml
```

### 3. Simulate Mode

**Purpose**: Run real-time adaptive detection simulation with streaming data.

**Use Cases**:
- Test adaptive component behavior
- Evaluate real-time detection performance
- Test response system integration
- Simulate production environment

**Basic Usage**:
```bash
python main.py --mode simulate
```

**What Happens**:
1. Loads trained models
2. Creates adaptive detector with best model
3. Generates streaming data with attack injection
4. Processes data in batches with adaptive thresholding
5. Executes automated responses for detected threats
6. Logs all detection and response activities
7. Generates simulation visualization

**Output Files**:
- `results/reports/simulation_results.csv` - Detailed simulation logs
- `results/plots/simulation_results.png` - Simulation visualization
- `results/logs/response_logs.json` - Response system activity

**Simulation Features**:
- Streaming data processing
- Dynamic threshold adjustment
- Concept drift simulation
- Automated threat response
- Real-time performance tracking

**Simulate Mode Examples**:

```bash
# Basic simulation
python main.py --mode simulate

# Simulation with verbose output
python main.py --mode simulate --verbose

# Long simulation with custom parameters
# (Update simulation parameters in config/params.yaml)
python main.py --mode simulate --config config/params.sim.yaml
```

### 4. All Mode

**Purpose**: Execute the complete pipeline (train → test → simulate).

**Use Cases**:
- Complete system validation
- End-to-end testing
- Initial system setup
- Full pipeline execution

**Basic Usage**:
```bash
python main.py --mode all
```

**What Happens**:
1. Executes train mode
2. Executes test mode
3. Executes simulate mode
4. Generates comprehensive reports

**All Mode Examples**:

```bash
# Complete pipeline
python main.py --mode all

# Complete pipeline with verbose output
python main.py --mode all --verbose

# Complete pipeline with custom configuration
python main.py --mode all --config config/params.full.yaml
```

## Command-Line Options

### Available Options

| Option | Type | Description | Default |
|--------|------|-------------|---------|
| `--mode` | string | Execution mode (train, test, simulate, all) | `all` |
| `--config` | string | Path to configuration file | `config/params.yaml` |
| `--verbose` | flag | Enable verbose logging | `false` |

### Option Details

#### `--mode`

Specifies the execution mode:

```bash
python main.py --mode train
python main.py --mode test
python main.py --mode simulate
python main.py --mode all
```

#### `--config`

Specifies a custom configuration file:

```bash
python main.py --config config/params.dev.yaml
python main.py --config /path/to/custom_config.yaml
```

#### `--verbose`

Enables detailed logging output:

```bash
python main.py --verbose
```

This enables debug-level logging and shows detailed progress information.

### Combining Options

Options can be combined in any order:

```bash
python main.py --mode train --verbose --config config/params.dev.yaml
python main.py --verbose --mode simulate
python main.py --config config/params.test.yaml --mode test
```

## Practical Examples

### Example 1: First-Time Setup

Set up and run the system for the first time:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create directory structure
mkdir -p data/raw data/processed results/models results/logs results/plots results/reports

# 3. Download datasets (manual step)
# Place NSL-KDD datasets in data/raw/

# 4. Update configuration
# Edit config/params.yaml to set dataset paths

# 5. Run complete pipeline
python main.py --mode all --verbose
```

### Example 2: Quick Model Training

Train models quickly with minimal output:

```bash
python main.py --mode train
```

### Example 3: Testing Specific Attack Type

Test models against a specific attack type by modifying the test scenarios:

```python
# In main.py, modify the test_scenarios list:
test_scenarios = [
    ("DoS", 500, 0.8),  # More DoS samples
]

# Then run:
python main.py --mode test
```

### Example 4: Adaptive Simulation

Run a focused adaptive simulation:

```bash
# Update config/params.yaml for simulation:
simulation:
  total_samples: 5000
  attack_probability: 0.15
  concept_drift: true

# Run simulation:
python main.py --mode simulate --verbose
```

### Example 5: Development Testing

Use development configuration for faster iteration:

```bash
# Create config/params.dev.yaml with reduced parameters
python main.py --mode train --config config/params.dev.yaml
```

### Example 6: Production Deployment

Use production configuration for deployment:

```bash
# Create config/params.prod.yaml with optimized parameters
python main.py --mode all --config config/params.prod.yaml
```

### Example 7: Model Comparison

Compare different model configurations:

```bash
# Train with default config
python main.py --mode train --config config/params.yaml

# Train with different random forest parameters
# Edit config/params.yaml, then:
python main.py --mode train --config config/params_rf2.yaml

# Compare results in results/reports/model_comparison.csv
```

### Example 8: Custom Dataset

Use a custom dataset:

```bash
# 1. Place custom dataset in data/raw/
# 2. Update config/params.yaml:
data:
  train_path: "data/raw/my_custom_train.csv"
  test_path: "data/raw/my_custom_test.csv"
  dataset_type: "custom"

# 3. Run training
python main.py --mode train
```

## Advanced Usage

### Programmatic Usage

Use ACDS components programmatically in your own scripts:

```python
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from src.preprocessing.data_preprocessor import DataPreprocessor
from src.models.detection_models import DetectionModels
from src.models.adaptive_component import AdaptiveDetector
from src.simulation.attack_simulator import AttackSimulator
from src.utils.visualization import Visualizer

# Initialize components
preprocessor = DataPreprocessor()
detector = DetectionModels()
simulator = AttackSimulator()
visualizer = Visualizer()

# Preprocess data
data = preprocessor.preprocess(
    train_path="data/raw/KDDTrain+.txt",
    test_path="data/raw/KDDTest+.txt",
    feature_selection=True,
    n_features=20
)

# Train models
detector.initialize_models()
summary = detector.train_all_models(
    data["X_train"].values,
    data["y_train"].values,
    data["X_test"].values,
    data["y_test"].values
)

# Get best model
best_model = detector.get_best_model()
print(f"Best model: {detector.best_model_name}")

# Create adaptive detector
adaptive = AdaptiveDetector(
    base_model=best_model,
    window_size=100,
    adaptation_rate=0.1
)

# Generate attack data
X_attack = simulator.generate_dos_attack(100, 0.7)

# Make predictions
for i in range(len(X_attack)):
    X_sample = X_attack[i:i+1]
    pred, conf = adaptive.predict(X_sample, true_label=1)
    print(f"Sample {i}: Prediction={pred}, Confidence={conf:.3f}")
```

### Custom Processing Pipeline

Create a custom preprocessing pipeline:

```python
from src.preprocessing.data_preprocessor import DataPreprocessor
from src.preprocessing.clean_data import load_data, handle_missing_values
from src.preprocessing.feature_selection import select_features

# Load and clean data
train_df = load_data("data/raw/KDDTrain+.txt")
train_df = handle_missing_values(train_df)

# Custom feature selection
X = train_df.iloc[:, :-1]
y = train_df.iloc[:, -1]
X_selected, _ = select_features(X, y, X, n_features=15)

# Use selected features
print(f"Selected {X_selected.shape[1]} features")
```

### Ensemble Model Usage

Use ensemble methods for improved detection:

```python
from src.models.ensemble_models import create_ensemble, weighted_voting
from src.models.detection_models import DetectionModels

# Train individual models
detector = DetectionModels()
detector.initialize_models()
detector.train_all_models(X_train, y_train, X_test, y_test)

# Create ensemble
ensemble = create_ensemble(
    detector.models,
    weights=[0.4, 0.3, 0.2, 0.1]  # RF, DT, KNN, IF
)

# Make ensemble predictions
predictions = weighted_voting(ensemble, X_test)
```

### Custom Response Actions

Implement custom response actions:

```python
from src.response.response_handler import ResponseHandler
from src.response.automated_actions import block_ip, send_notification

# Create response handler
handler = ResponseHandler("results/logs/custom_responses.json")

# Custom alert handling
def custom_alert_handler(alert_data):
    threat_score = alert_data["threat_score"]
    
    if threat_score > 0.9:
        # High confidence - block immediately
        block_ip(alert_data["ip_address"])
        send_notification(alert_data, "critical")
    elif threat_score > 0.7:
        # Medium confidence - monitor closely
        send_notification(alert_data, "warning")
    else:
        # Low confidence - log only
        handler.log_response(alert_data, "low_priority")

# Use custom handler
alert_data = {
    "ip_address": "192.168.1.100",
    "threat_score": 0.85,
    "detection_type": "anomaly"
}
custom_alert_handler(alert_data)
```

### Batch Processing

Process multiple datasets in batch:

```python
import glob
from pathlib import Path

datasets = glob.glob("data/raw/batch_*.csv")

for dataset_path in datasets:
    print(f"Processing {dataset_path}")
    
    # Update config for this dataset
    config["data"]["train_path"] = dataset_path
    
    # Process
    preprocessor = DataPreprocessor()
    data = preprocessor.preprocess(
        train_path=dataset_path,
        test_path=dataset_path.replace("train", "test"),
        feature_selection=True,
        n_features=20
    )
    
    # Train and save
    detector = DetectionModels()
    detector.initialize_models()
    detector.train_all_models(
        data["X_train"].values,
        data["y_train"].values,
        data["X_test"].values,
        data["y_test"].values
    )
    
    # Save with dataset-specific name
    dataset_name = Path(dataset_path).stem
    # Save results...
```

## Integration Examples

### Integration with SIEM Systems

```python
import json
import requests

def send_to_siem(alert_data):
    """Send alert to SIEM system"""
    siem_url = "https://your-siem.com/api/alerts"
    headers = {"Authorization": "Bearer your_token"}
    
    response = requests.post(siem_url, json=alert_data, headers=headers)
    return response.json()

# Modify response handler to use SIEM
from src.response.response_handler import ResponseHandler

class SIEMResponseHandler(ResponseHandler):
    def handle_alert(self, alert_data):
        # Original handling
        super().handle_alert(alert_data)
        
        # Send to SIEM
        siem_response = send_to_siem(alert_data)
        print(f"SIEM response: {siem_response}")
```

### Integration with Network Monitoring

```python
import pcapng
from scapy.all import rdpcap

def process_network_traffic(pcap_file):
    """Process network traffic from PCAP file"""
    packets = rdpcap(pcap_file)
    
    # Extract features from packets
    features = extract_packet_features(packets)
    
    # Use ACDS for detection
    from src.models.detection_models import DetectionModels
    detector = DetectionModels()
    detector.load_model("random_forest")
    
    predictions = detector.models["random_forest"].predict(features)
    
    return predictions

def extract_packet_features(packets):
    """Extract ML features from network packets"""
    # Implement feature extraction
    pass
```

### REST API Integration

```python
from flask import Flask, request, jsonify
from src.models.detection_models import DetectionModels

app = Flask(__name__)
detector = DetectionModels()
detector.load_model("random_forest")

@app.route('/detect', methods=['POST'])
def detect_threat():
    """API endpoint for threat detection"""
    data = request.json
    features = data['features']
    
    # Make prediction
    prediction = detector.models["random_forest"].predict([features])
    confidence = detector.models["random_forest"].predict_proba([features])
    
    return jsonify({
        'prediction': int(prediction[0]),
        'confidence': float(confidence[0][1])
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

## Troubleshooting

### Common Issues and Solutions

#### Issue: "Dataset not found"

**Problem**: System cannot find the specified dataset file.

**Solution**:
```bash
# Check if dataset exists
ls -la data/raw/

# Verify path in config/params.yaml
cat config/params.yaml | grep train_path

# Update path if necessary
```

#### Issue: "Model not found"

**Problem**: Cannot load trained model for testing/simulation.

**Solution**:
```bash
# Check if model file exists
ls -la results/models/

# Re-train models if missing
python main.py --mode train

# Check model name in config
```

#### Issue: "Memory error during training"

**Problem**: System runs out of memory during model training.

**Solution**:
```yaml
# Reduce features in config/params.yaml
preprocessing:
  n_features: 10  # Reduce from 20

# Reduce model complexity
models:
  random_forest:
    n_estimators: 50  # Reduce from 100
```

#### Issue: "Poor detection performance"

**Problem**: Models have low detection rates.

**Solution**:
```yaml
# Increase model complexity
models:
  random_forest:
    n_estimators: 200
    max_depth: 15

# Adjust adaptive parameters
adaptive:
  initial_threshold: 0.4  # Lower threshold
  alpha: 0.05  # Slower adaptation
```

#### Issue: "Configuration file error"

**Problem**: YAML configuration file has syntax errors.

**Solution**:
```python
# Validate YAML syntax
import yaml
try:
    with open('config/params.yaml', 'r') as f:
        config = yaml.safe_load(f)
    print("Configuration is valid")
except yaml.YAMLError as e:
    print(f"YAML error: {e}")
```

### Debug Mode

Enable comprehensive debugging:

```bash
python main.py --mode all --verbose
```

Add additional logging in code:

```python
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Add debug statements
logger.debug(f"Processing sample {i}: {X_sample}")
logger.debug(f"Current threshold: {adaptive.threshold}")
```

### Performance Profiling

Profile system performance:

```python
import cProfile
import pstats

def profile_mode():
    profiler = cProfile.Profile()
    profiler.enable()
    
    # Run your code
    python main.py --mode train
    
    profiler.disable()
    stats = pstats.Stats(profiler)
    stats.sort_stats('cumulative')
    stats.print_stats(20)
```

## Best Practices

### Development Workflow

1. **Start with train mode** to establish baseline performance
2. **Use test mode** to validate against attack scenarios
3. **Run simulate mode** to test adaptive behavior
4. **Use all mode** for final validation

### Configuration Management

1. **Keep separate configs** for development, testing, and production
2. **Version control configurations** (except sensitive data)
3. **Document custom parameters** in comments
4. **Validate configurations** before use

### Performance Optimization

1. **Start with default parameters** and adjust incrementally
2. **Use feature selection** to reduce dimensionality
3. **Enable parallel processing** where available
4. **Monitor memory usage** during training

### Result Management

1. **Regularly clean old results** to save disk space
2. **Archive important results** with timestamps
3. **Document result interpretations** in reports
4. **Use version control** for analysis scripts

## Additional Resources

- [Configuration Guide](CONFIGURATION.md) - Detailed parameter documentation
- [Architecture](ARCHITECTURE.md) - System architecture and components
- [Installation](INSTALLATION.md) - Setup and installation instructions
- [Testing](TESTING.md) - Testing guidelines and procedures