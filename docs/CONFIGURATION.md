# Configuration Guide

This document provides comprehensive information about configuring the Adaptive Cyber Defense System (ACDS), including all available parameters, their purposes, and recommended values.

## Configuration Files

The ACDS uses two main configuration files:

1. **`config/params.yaml`** - Model parameters, preprocessing settings, adaptive component settings
2. **`config/paths.yaml`** - File paths for datasets, models, and results

## File Path Configuration (`config/paths.yaml`)

### Directory Structure Configuration

```yaml
paths:
  # Data directories
  raw_data: "data/raw"
  processed_data: "data/processed"
  
  # Results directories
  models: "results/models"
  logs: "results/logs"
  plots: "results/plots"
  results: "results/reports"
```

### Parameters Explanation

| Parameter | Type | Description | Default |
|-----------|------|-------------|---------|
| `raw_data` | string | Path to directory containing raw datasets | `data/raw` |
| `processed_data` | string | Path to directory for processed data | `data/processed` |
| `models` | string | Path to directory for saved models | `results/models` |
| `logs` | string | Path to directory for log files | `results/logs` |
| `plots` | string | Path to directory for visualization outputs | `results/plots` |
| `results` | string | Path to directory for evaluation reports | `results/reports` |

### Path Configuration Best Practices

- **Use relative paths** for portability across systems
- **Ensure directories exist** before running the system
- **Use forward slashes** (`/`) even on Windows for compatibility
- **Avoid spaces** in directory names
- **Use absolute paths** when integrating with other systems

## System Parameters (`config/params.yaml`)

### Data Configuration

```yaml
data:
  train_path: "data/raw/KDDTrain+.txt"
  test_path: "data/raw/KDDTest+.txt"
  dataset_type: "NSL-KDD"
  
  # Data loading options
  delimiter: ","
  header: false
  encoding: "utf-8"
  
  # Data quality settings
  handle_missing: "mean"  # Options: mean, median, mode, drop
  remove_duplicates: true
  random_state: 42
```

#### Data Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `train_path` | string | Path to training dataset | Valid file path |
| `test_path` | string | Path to test dataset | Valid file path |
| `dataset_type` | string | Type of dataset being used | `NSL-KDD`, `CIC-IDS2017` |
| `delimiter` | string | CSV delimiter character | `,`, `\t`, `;` |
| `header` | boolean | Whether dataset has header row | `true`, `false` |
| `encoding` | string | File encoding | `utf-8`, `latin-1`, `ascii` |
| `handle_missing` | string | Strategy for missing values | `mean`, `median`, `mode`, `drop` |
| `remove_duplicates` | boolean | Remove duplicate records | `true`, `false` |
| `random_state` | integer | Random seed for reproducibility | Any integer |

### Preprocessing Configuration

```yaml
preprocessing:
  # Feature selection
  feature_selection: true
  n_features: 20
  selection_method: "mutual_info"  # Options: mutual_info, chi2, rfe, correlation
  
  # Normalization
  normalization: true
  scaler: "standard"  # Options: standard, minmax, robust
  
  # Categorical encoding
  encode_categorical: true
  encoding_method: "label"  # Options: label, onehot, target
  
  # Train-test split
  test_size: 0.2
  stratify: true
```

#### Preprocessing Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `feature_selection` | boolean | Enable feature selection | `true`, `false` |
| `n_features` | integer | Number of features to select | `1` to total features |
| `selection_method` | string | Feature selection algorithm | `mutual_info`, `chi2`, `rfe`, `correlation` |
| `normalization` | boolean | Enable feature normalization | `true`, `false` |
| `scaler` | string | Normalization method | `standard`, `minmax`, `robust` |
| `encode_categorical` | boolean | Enable categorical encoding | `true`, `false` |
| `encoding_method` | string | Categorical encoding method | `label`, `onehot`, `target` |
| `test_size` | float | Proportion of data for testing | `0.1` to `0.5` |
| `stratify` | boolean | Stratified split for imbalanced data | `true`, `false` |

### Model Configuration

```yaml
models:
  # Random Forest
  random_forest:
    n_estimators: 100
    max_depth: 10
    min_samples_split: 2
    min_samples_leaf: 1
    random_state: 42
    n_jobs: -1
    class_weight: "balanced"
  
  # Decision Tree
  decision_tree:
    max_depth: 10
    min_samples_split: 2
    min_samples_leaf: 1
    random_state: 42
    class_weight: "balanced"
  
  # K-Nearest Neighbors
  knn:
    n_neighbors: 5
    algorithm: "auto"  # Options: auto, ball_tree, kd_tree, brute
    weights: "distance"  # Options: uniform, distance
    n_jobs: -1
  
  # Isolation Forest
  isolation_forest:
    n_estimators: 100
    contamination: 0.1
    max_samples: "auto"
    random_state: 42
    n_jobs: -1
```

#### Model Parameters

##### Random Forest

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `n_estimators` | integer | Number of trees in forest | `10` to `500` |
| `max_depth` | integer | Maximum tree depth | `1` to `None` (unlimited) |
| `min_samples_split` | integer | Minimum samples to split | `2` to `20` |
| `min_samples_leaf` | integer | Minimum samples per leaf | `1` to `20` |
| `random_state` | integer | Random seed | Any integer |
| `n_jobs` | integer | Parallel jobs | `-1` (all cores), `1`, `2`, etc. |
| `class_weight` | string | Class weighting | `balanced`, `None` |

##### Decision Tree

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `max_depth` | integer | Maximum tree depth | `1` to `None` (unlimited) |
| `min_samples_split` | integer | Minimum samples to split | `2` to `20` |
| `min_samples_leaf` | integer | Minimum samples per leaf | `1` to `20` |
| `random_state` | integer | Random seed | Any integer |
| `class_weight` | string | Class weighting | `balanced`, `None` |

##### K-Nearest Neighbors

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `n_neighbors` | integer | Number of neighbors | `1` to `50` |
| `algorithm` | string | Algorithm for nearest neighbors | `auto`, `ball_tree`, `kd_tree`, `brute` |
| `weights` | string | Weight function | `uniform`, `distance` |
| `n_jobs` | integer | Parallel jobs | `-1` (all cores), `1`, `2`, etc. |

##### Isolation Forest

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `n_estimators` | integer | Number of trees | `50` to `500` |
| `contamination` | float | Expected contamination rate | `0.01` to `0.5` |
| `max_samples` | string/integer | Number of samples | `auto`, integer |
| `random_state` | integer | Random seed | Any integer |
| `n_jobs` | integer | Parallel jobs | `-1` (all cores), `1`, `2`, etc. |

### Adaptive Component Configuration

```yaml
adaptive:
  # Adaptive threshold settings
  initial_threshold: 0.5
  alpha: 0.1  # EWMA smoothing factor (0 < alpha < 1)
  window_size: 100
  metric: "f1"  # Options: f1, precision, recall, accuracy
  
  # Concept drift detection
  drift_detection: true
  drift_threshold: 0.05
  drift_window: 50
  
  # Adaptation settings
  adaptation_rate: 0.1
  min_threshold: 0.1
  max_threshold: 0.9
  update_frequency: 10  # Update every N samples
```

#### Adaptive Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `initial_threshold` | float | Starting detection threshold | `0.0` to `1.0` |
| `alpha` | float | EWMA smoothing factor | `0.01` to `0.99` |
| `window_size` | integer | Performance history window size | `10` to `1000` |
| `metric` | string | Optimization metric | `f1`, `precision`, `recall`, `accuracy` |
| `drift_detection` | boolean | Enable concept drift detection | `true`, `false` |
| `drift_threshold` | float | Drift detection threshold | `0.01` to `0.5` |
| `drift_window` | integer | Window for drift detection | `10` to `500` |
| `adaptation_rate` | float | Rate of threshold adaptation | `0.01` to `0.5` |
| `min_threshold` | float | Minimum allowed threshold | `0.0` to `1.0` |
| `max_threshold` | float | Maximum allowed threshold | `0.0` to `1.0` |
| `update_frequency` | integer | Update threshold every N samples | `1` to `100` |

### Simulation Configuration

```yaml
simulation:
  # Streaming data settings
  total_samples: 10000
  batch_size: 100
  attack_probability: 0.1
  
  # Concept drift settings
  concept_drift: true
  drift_start: 2000  # Sample when drift starts
  drift_severity: 0.3
  
  # Attack scenarios
  attack_types:
    - "DoS"
    - "Probe"
    - "R2L"
    - "U2R"
  
  # Simulation duration
  max_duration: 3600  # seconds
  sample_interval: 0.1  # seconds between samples
```

#### Simulation Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `total_samples` | integer | Total samples in simulation | `100` to `100000` |
| `batch_size` | integer | Samples per processing batch | `10` to `1000` |
| `attack_probability` | float | Probability of attack in traffic | `0.01` to `0.5` |
| `concept_drift` | boolean | Enable concept drift simulation | `true`, `false` |
| `drift_start` | integer | Sample when drift begins | `0` to `total_samples` |
| `drift_severity` | float | Severity of concept drift | `0.0` to `1.0` |
| `attack_types` | list | Attack types to simulate | List of attack names |
| `max_duration` | integer | Maximum simulation duration (seconds) | `60` to `86400` |
| `sample_interval` | float | Time between samples (seconds) | `0.01` to `10.0` |

### Response System Configuration

```yaml
response:
  # Alert handling
  alert_threshold: 0.7
  confidence_threshold: 0.8
  
  # Response actions
  auto_response: true
  response_delay: 0  # seconds
  
  # Action settings
  block_ip: true
  rate_limit: true
  rate_limit_threshold: 100  # requests per minute
  redirect_traffic: false
  send_notification: true
  
  # Notification settings
  notification_email: "security@example.com"
  notification_webhook: null
  
  # Logging
  log_responses: true
  log_file: "results/logs/response_logs.json"
```

#### Response Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `alert_threshold` | float | Threshold for generating alerts | `0.0` to `1.0` |
| `confidence_threshold` | float | Minimum confidence for response | `0.0` to `1.0` |
| `auto_response` | boolean | Enable automated responses | `true`, `false` |
| `response_delay` | integer | Delay before response (seconds) | `0` to `300` |
| `block_ip` | boolean | Enable IP blocking action | `true`, `false` |
| `rate_limit` | boolean | Enable rate limiting action | `true`, `false` |
| `rate_limit_threshold` | integer | Rate limit (requests/minute) | `10` to `1000` |
| `redirect_traffic` | boolean | Enable traffic redirection | `true`, `false` |
| `send_notification` | boolean | Enable notifications | `true`, `false` |
| `notification_email` | string | Email for notifications | Valid email address |
| `notification_webhook` | string | Webhook URL for notifications | Valid URL or `null` |
| `log_responses` | boolean | Log response actions | `true`, `false` |
| `log_file` | string | Path to response log file | Valid file path |

### Logging Configuration

```yaml
logging:
  # Log levels
  level: "INFO"  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
  
  # Log files
  log_file: "logs/acds.log"
  log_format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  
  # Log rotation
  max_bytes: 10485760  # 10MB
  backup_count: 5
  
  # Console logging
  console_logging: true
  console_level: "INFO"
```

#### Logging Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `level` | string | Minimum log level | `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` |
| `log_file` | string | Path to main log file | Valid file path |
| `log_format` | string | Log message format | Python logging format string |
| `max_bytes` | integer | Maximum log file size before rotation | `1048576` (1MB) to `104857600` (100MB) |
| `backup_count` | integer | Number of backup log files | `1` to `10` |
| `console_logging` | boolean | Enable console output | `true`, `false` |
| `console_level` | string | Console log level | `DEBUG`, `INFO`, `WARNING`, `ERROR` |

### Visualization Configuration

```yaml
visualization:
  # Plot settings
  figure_size: [12, 8]
  dpi: 200
  style: "seaborn"  # Options: seaborn, ggplot, default
  
  # Color schemes
  color_palette: "Set2"
  colormap: "viridis"
  
  # Plot types
  show_plots: true
  save_plots: true
  plot_format: "png"  # Options: png, pdf, svg
  
  # Specific plots
  plot_confusion_matrix: true
  plot_roc_curves: true
  plot_feature_importance: true
  plot_threshold_history: true
```

#### Visualization Parameters

| Parameter | Type | Description | Options/Range |
|-----------|------|-------------|---------------|
| `figure_size` | list | Default figure size [width, height] | `[6, 4]` to `[20, 15]` |
| `dpi` | integer | Plot resolution | `100` to `300` |
| `style` | string | Matplotlib style | `seaborn`, `ggplot`, `default` |
| `color_palette` | string | Seaborn color palette | Any seaborn palette name |
| `colormap` | string | Matplotlib colormap | Any matplotlib colormap |
| `show_plots` | boolean | Display plots interactively | `true`, `false` |
| `save_plots` | boolean | Save plots to files | `true`, `false` |
| `plot_format` | string | Plot file format | `png`, `pdf`, `svg` |
| `plot_confusion_matrix` | boolean | Generate confusion matrix plots | `true`, `false` |
| `plot_roc_curves` | boolean | Generate ROC curve plots | `true`, `false` |
| `plot_feature_importance` | boolean | Generate feature importance plots | `true`, `false` |
| `plot_threshold_history` | boolean | Generate threshold history plots | `true`, `false` |

## Configuration Best Practices

### Performance Optimization

1. **Model Selection**
   - Use Random Forest for balanced performance
   - Use Isolation Forest for anomaly detection
   - Use KNN for smaller datasets
   - Use Decision Tree for interpretability

2. **Feature Selection**
   - Start with 15-25 features for NSL-KDD
   - Use mutual information for most datasets
   - Reduce features if training is slow

3. **Adaptive Settings**
   - Start with `alpha=0.1` for smooth adaptation
   - Use `window_size=100` for stable performance
   - Set `metric=f1` for balanced detection

4. **Simulation Settings**
   - Use `batch_size=100` for real-time simulation
   - Set `attack_probability=0.1` for realistic scenarios
   - Enable concept drift for adaptive testing

### Memory Management

1. **Large Datasets**
   - Reduce `n_features` to decrease memory usage
   - Use `batch_size` in simulation for streaming
   - Enable `remove_duplicates` to reduce data size

2. **Model Storage**
   - Save only the best model to save disk space
   - Use joblib compression for model files
   - Clean up old model files periodically

### Security Considerations

1. **Path Security**
   - Use absolute paths for sensitive data
   - Validate file paths in configuration
   - Restrict write permissions to results directories

2. **Parameter Security**
   - Don't commit sensitive parameters to version control
   - Use environment variables for sensitive settings
   - Validate configuration values on load

## Configuration Validation

### YAML Validation

Validate your configuration files before running:

```python
import yaml

def validate_config(config_path):
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        print(f"✓ {config_path} is valid YAML")
        return config
    except yaml.YAMLError as e:
        print(f"✗ {config_path} has YAML errors: {e}")
        return None

# Validate both config files
validate_config('config/params.yaml')
validate_config('config/paths.yaml')
```

### Parameter Validation

Check if required parameters are present:

```python
def check_required_params(config, required_params):
    missing = []
    for param in required_params:
        if '.' in param:
            parts = param.split('.')
            if parts[0] not in config or parts[1] not in config[parts[0]]:
                missing.append(param)
        else:
            if param not in config:
                missing.append(param)
    
    if missing:
        print(f"Missing parameters: {missing}")
        return False
    return True

# Check for critical parameters
required = [
    'data.train_path',
    'data.test_path',
    'preprocessing.feature_selection',
    'models.random_forest',
    'adaptive.initial_threshold'
]

config = yaml.safe_load(open('config/params.yaml'))
check_required_params(config, required)
```

## Configuration Profiles

### Development Profile

```yaml
# config/params.dev.yaml
data:
  dataset_type: "NSL-KDD"
preprocessing:
  n_features: 10  # Fewer features for faster training
  test_size: 0.3  # Larger test set for validation
models:
  random_forest:
    n_estimators: 50  # Fewer trees for speed
simulation:
  total_samples: 1000  # Smaller simulation
```

### Production Profile

```yaml
# config/params.prod.yaml
data:
  dataset_type: "CIC-IDS2017"
preprocessing:
  n_features: 30  # More features for accuracy
  test_size: 0.2
models:
  random_forest:
    n_estimators: 200  # More trees for accuracy
simulation:
  total_samples: 10000  # Larger simulation
```

### Testing Profile

```yaml
# config/params.test.yaml
data:
  dataset_type: "NSL-KDD"
preprocessing:
  n_features: 5  # Minimal features for speed
  test_size: 0.5
models:
  random_forest:
    n_estimators: 10  # Minimal trees for speed
simulation:
  total_samples: 100  # Minimal simulation
```

## Using Custom Configuration

Load custom configuration files:

```bash
python main.py --config config/params.dev.yaml --mode train
```

Or programmatically:

```python
from main import load_config

# Load custom configuration
config = load_config("config/params.dev.yaml")

# Use configuration
preprocessor = DataPreprocessor(config)
```

## Configuration Migration

When updating configuration format:

1. **Backup current configuration**
   ```bash
   cp config/params.yaml config/params.yaml.backup
   ```

2. **Update configuration structure**
   - Add new parameters with default values
   - Remove deprecated parameters
   - Update parameter types if needed

3. **Validate new configuration**
   ```python
   # Run validation script
   python scripts/validate_config.py
   ```

4. **Test with new configuration**
   ```bash
   python main.py --mode train --config config/params.yaml
   ```

## Troubleshooting Configuration Issues

### Common Configuration Errors

**Error: "Key not found in configuration"**
- Solution: Check parameter spelling and structure
- Verify configuration file is properly formatted

**Error: "Invalid parameter value"**
- Solution: Check parameter value ranges and types
- Refer to parameter tables in this document

**Error: "Path does not exist"**
- Solution: Verify directory structure exists
- Create missing directories using installation guide

**Error: "YAML parsing error"**
- Solution: Validate YAML syntax
- Check for proper indentation and quotes

### Debug Mode

Enable debug logging for configuration issues:

```yaml
logging:
  level: "DEBUG"
  console_logging: true
  console_level: "DEBUG"
```

## Configuration Changelog

### Version History

- **v1.0** - Initial configuration structure
- **v1.1** - Added adaptive component parameters
- **v1.2** - Added response system configuration
- **v1.3** - Added visualization parameters

### Breaking Changes

- **v1.2**: `response.auto_block` renamed to `response.block_ip`
- **v1.1**: `adaptive.threshold` split into `adaptive.initial_threshold` and `adaptive.min_threshold`

## Additional Resources

- [YAML Specification](https://yaml.org/spec/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Project Architecture](ARCHITECTURE.md)
- [Installation Guide](INSTALLATION.md)