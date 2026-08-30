# System Architecture

This document provides a detailed overview of the Adaptive Cyber Defense System (ACDS) architecture, including component design, data flow, and interaction patterns.

## High-Level Architecture

The ACDS follows a modular, layered architecture designed for scalability, maintainability, and extensibility. The system is organized into five main modules:

```
┌─────────────────────────────────────────────────────────────┐
│                     Main Execution Layer                     │
│                          (main.py)                           │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
┌───────▼──────┐ ┌──▼────────┐ ┌▼──────────────┐
│Preprocessing │ │  Models   │ │  Simulation   │
│   Module     │ │  Module   │ │    Module     │
└───────┬──────┘ └──┬────────┘ └──────┬───────┘
        │           │                │
        └───────────┼────────────────┘
                    │
           ┌────────▼────────┐
           │  Response       │
           │  Module         │
           └────────┬────────┘
                    │
           ┌────────▼────────┐
           │  Utils          │
           │  Module         │
           └─────────────────┘
```

## Core Modules

### 1. Preprocessing Module (`src/preprocessing/`)

**Purpose**: Transform raw network traffic data into clean, normalized features suitable for machine learning models.

**Components**:

#### DataPreprocessor (`data_preprocessor.py`)
- **Responsibility**: Main preprocessing pipeline coordinator
- **Key Methods**:
  - `load_and_clean()`: Load and clean datasets
  - `encode_categorical()`: Encode categorical features
  - `preprocess()`: Complete preprocessing pipeline
  - `save_processed()`: Save processed data to disk

#### Clean Data (`clean_data.py`)
- **Responsibility**: Data cleaning and basic transformation
- **Functions**:
  - `load_data()`: Load data from various formats
  - `handle_missing_values()`: Impute or remove missing values
  - `remove_duplicates()`: Remove duplicate records
  - `normalize_data()`: Basic data normalization

#### Feature Selection (`feature_selection.py`)
- **Responsibility**: Select most relevant features for detection
- **Methods**:
  - `select_features()`: Apply feature selection algorithms
  - Supported methods: correlation-based, mutual information, RFE

#### Normalize Data (`normalize_data.py`)
- **Responsibility**: Feature scaling and normalization
- **Methods**:
  - `normalize_features()`: Apply scaling transformations
  - Supported scalers: StandardScaler, MinMaxScaler, RobustScaler

**Data Flow**:
```
Raw Data → Load → Clean → Encode → Feature Selection → Normalize → Save
```

### 2. Models Module (`src/models/`)

**Purpose**: Implement and manage machine learning models for threat detection and adaptive response.

**Components**:

#### DetectionModels (`detection_models.py`)
- **Responsibility**: Manage multiple detection models
- **Key Methods**:
  - `initialize_models()`: Initialize all model instances
  - `train_model()`: Train individual models
  - `evaluate_model()`: Evaluate model performance
  - `train_all_models()`: Train and evaluate all models
  - `get_best_model()`: Retrieve best performing model
  - `load_model()`: Load saved models from disk

**Supported Models**:
- Random Forest Classifier
- Decision Tree Classifier
- K-Nearest Neighbors (KNN)
- Isolation Forest (anomaly detection)

#### Baseline Models (`baseline_models.py`)
- **Responsibility**: Individual model training functions
- **Functions**:
  - `train_random_forest()`: Train Random Forest
  - `train_isolation_forest()`: Train Isolation Forest
  - `train_decision_tree()`: Train Decision Tree
  - `train_knn()`: Train KNN
  - `evaluate_model()`: Generic model evaluation
  - `save_model()`: Save model to disk

#### Adaptive Component (`adaptive_component.py`)
- **Responsibility**: Implement adaptive detection mechanisms
- **Classes**:
  - `AdaptiveThreshold`: Dynamic threshold adjustment using EWMA
  - `AdaptiveCyberDefenseSystem`: Complete adaptive detection system
  - `AdaptiveDetector`: Real-time adaptive detection wrapper
  - `EnsembleAdaptiveDetector`: Ensemble of adaptive detectors

**Adaptive Features**:
- Dynamic threshold adjustment
- Concept drift detection
- Real-time performance optimization
- Ensemble learning for robustness

#### Ensemble Models (`ensemble_models.py`)
- **Responsibility**: Implement ensemble methods
- **Methods**:
  - `create_ensemble()`: Combine multiple models
  - `weighted_voting()`: Weighted ensemble predictions
  - `stacking_ensemble()`: Stacked generalization

**Model Management Flow**:
```
Initialize → Train → Evaluate → Save → Load → Predict
```

### 3. Simulation Module (`src/simulation/`)

**Purpose**: Generate synthetic attack scenarios and test system resilience.

**Components**:

#### Attack Simulator (`attack_simulator.py`)
- **Responsibility**: Generate various attack types
- **Methods**:
  - `generate_dos_attack()`: Generate Denial of Service attacks
  - `generate_probe_attack()`: Generate probing/reconnaissance attacks
  - `generate_r2l_attack()`: Generate Remote to Local attacks
  - `generate_u2r_attack()`: Generate User to Root attacks
  - `create_streaming_scenario()`: Create streaming data with attacks
  - `inject_concept_drift()`: Inject concept drift into data

**Attack Types**:
- **DoS**: Denial of Service (e.g., SYN flood, UDP flood)
- **Probe**: Reconnaissance (e.g., port scanning, ping sweep)
- **R2L**: Remote to Local (e.g., guess password, ftp write)
- **U2R**: User to Root (e.g., buffer overflow, rootkit)

#### Test Performance (`test_performance.py`)
- **Responsibility**: Performance testing and benchmarking
- **Methods**:
  - `run_performance_tests()`: Execute performance test suite
  - `measure_detection_latency()`: Measure detection time
  - `stress_test()`: Test system under high load
  - `generate_performance_report()`: Create performance reports

**Simulation Flow**:
```
Normal Traffic → Attack Injection → Concept Drift → Streaming → Detection
```

### 4. Response Module (`src/response/`)

**Purpose**: Handle automated threat response and alert management.

**Components**:

#### Response Handler (`response_handler.py`)
- **Responsibility**: Manage threat alerts and responses
- **Classes**:
  - `ResponseHandler`: Core alert handling logic
  - `AutomatedResponseSystem`: Automated response orchestration

**Key Methods**:
- `handle_alert()`: Process incoming alerts
- `determine_response()`: Select appropriate response action
- `execute_response()`: Execute response actions
- `log_response()`: Log response activities
- `get_alert_statistics()`: Generate alert statistics

**Response Actions**:
- Block IP addresses
- Rate limiting
- Traffic redirection
- Alert notification
- Log enhanced monitoring

#### Automated Actions (`automated_actions.py`)
- **Responsibility**: Implement specific response actions
- **Functions**:
  - `block_ip()`: Block malicious IP addresses
  - `rate_limit()`: Apply rate limiting
  - `redirect_traffic()`: Redirect suspicious traffic
  - `send_notification()`: Send security notifications
  - `escalate_incident()`: Escalate to human analysts

**Response Flow**:
```
Alert → Analyze → Determine Action → Execute → Log → Monitor
```

### 5. Utils Module (`src/utils/`)

**Purpose**: Provide utility functions for logging, metrics, and visualization.

**Components**:

#### Logger (`logger.py`)
- **Responsibility**: Centralized logging configuration
- **Functions**:
  - `setup_logging()`: Configure logging system
  - `get_logger()`: Get named logger instances
  - `log_performance()`: Log performance metrics

**Logging Features**:
- File and console logging
- Rotating log files
- Structured logging
- Performance tracking

#### Metrics (`metrics.py`)
- **Responsibility**: Calculate and report performance metrics
- **Functions**:
  - `calculate_detection_rate()`: Calculate threat detection rate
  - `calculate_false_positive_rate()`: Calculate false positive rate
  - `calculate_false_negative_rate()`: Calculate false negative rate
  - `calculate_precision_recall()`: Calculate precision and recall
  - `generate_confusion_matrix()`: Generate confusion matrix
  - `calculate_roc_auc()`: Calculate ROC AUC score

#### Visualization (`visualization.py`)
- **Responsibility**: Create plots and visualizations
- **Class**: `Visualizer`
- **Methods**:
  - `plot_model_comparison()`: Compare model performances
  - `plot_confusion_matrices()`: Display confusion matrices
  - `plot_roc_curves()`: Plot ROC curves
  - `plot_simulation_results()`: Visualize simulation outcomes
  - `plot_threshold_history()`: Plot adaptive threshold changes
  - `plot_feature_importance()`: Display feature importance

**Visualization Types**:
- Bar charts (model comparison)
- Heatmaps (confusion matrices)
- Line plots (threshold history)
- ROC curves
- Feature importance plots
- Time series plots

## Data Flow Architecture

### Overall Pipeline

```
┌─────────────┐
│ Raw Data    │
└──────┬──────┘
       │
┌──────▼──────┐
│Preprocessing│
└──────┬──────┘
       │
┌──────▼──────┐     ┌──────────────┐
│ Feature     │────►│ Model        │
│ Engineering │     │ Training     │
└──────┬──────┘     └──────┬───────┘
       │                   │
┌──────▼──────┐     ┌──────▼───────┐
│ Normalized  │────►│ Model        │
│ Data        │     │ Evaluation   │
└──────┬──────┘     └──────┬───────┘
       │                   │
┌──────▼──────┐     ┌──────▼───────┐
│ Processed   │────►│ Best Model   │
│ Data        │     │ Selection    │
└──────┬──────┘     └──────┬───────┘
       │                   │
┌──────▼──────┐     ┌──────▼───────┐
│ Streaming   │────►│ Adaptive    │
│ Data        │     │ Detection   │
└──────┬──────┘     └──────┬───────┘
       │                   │
┌──────▼──────┐     ┌──────▼───────┐
│ Attack      │────►│ Automated    │
│ Simulation  │     │ Response    │
└─────────────┘     └──────┬───────┘
                           │
                   ┌───────▼───────┐
                   │ Visualization │
                   │ & Reporting  │
                   └───────────────┘
```

### Real-time Detection Flow

```
Network Traffic
       │
       ▼
┌──────────────┐
│ Data Ingestion│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Preprocessing│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Feature      │
│ Extraction   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ML Model     │
│ Prediction   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Adaptive     │
│ Threshold    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Decision     │
│ (Threat/Normal)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Response     │
│ System       │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Action       │
│ Execution    │
└──────────────┘
```

## Component Interactions

### Main Execution Orchestration

The `main.py` script orchestrates all components through four execution modes:

1. **Train Mode**: Preprocessing → Model Training → Evaluation
2. **Test Mode**: Load Model → Attack Simulation → Testing
3. **Simulate Mode**: Load Model → Streaming Data → Adaptive Detection → Response
4. **All Mode**: Complete pipeline execution

### Inter-Module Dependencies

```
main.py
  ├── DataPreprocessor
  │   ├── clean_data
  │   ├── feature_selection
  │   └── normalize_data
  ├── DetectionModels
  │   ├── baseline_models
  │   ├── adaptive_component
  │   └── ensemble_models
  ├── AttackSimulator
  │   └── test_performance
  ├── ResponseHandler
  │   └── automated_actions
  └── Visualizer
      ├── logger
      ├── metrics
      └── visualization
```

## Design Patterns

### 1. Strategy Pattern
- Used in model selection (different detection strategies)
- Used in response actions (different response strategies)

### 2. Observer Pattern
- Adaptive threshold updates based on performance metrics
- Response system observes detection events

### 3. Factory Pattern
- Model initialization in DetectionModels
- Attack generation in AttackSimulator

### 4. Singleton Pattern
- Logger configuration
- Configuration file loading

### 5. Template Method Pattern
- Preprocessing pipeline (load → clean → encode → normalize)
- Model training pipeline (initialize → train → evaluate → save)

## Scalability Considerations

### Horizontal Scaling
- Model training can be parallelized across multiple models
- Attack simulation can generate scenarios in parallel
- Data preprocessing can use batch processing

### Vertical Scaling
- Memory optimization for large datasets
- GPU acceleration for model training (future enhancement)
- Efficient data structures for streaming

### Performance Optimization
- Lazy loading of models
- Caching of preprocessed data
- Batch processing for streaming data
- Efficient feature selection algorithms

## Security Considerations

### Data Security
- Input validation for all data sources
- Sanitization of network traffic data
- Secure storage of trained models

### Model Security
- Model validation before deployment
- Protection against adversarial attacks
- Regular model retraining and updates

### System Security
- Secure configuration management
- Audit logging for all actions
- Role-based access control (future enhancement)

## Extension Points

### Adding New Models
1. Implement model in `baseline_models.py`
2. Add to `DetectionModels.initialize_models()`
3. Update configuration in `config/params.yaml`

### Adding New Attack Types
1. Implement generator in `attack_simulator.py`
2. Add to simulation scenarios in `main.py`
3. Update documentation

### Adding New Response Actions
1. Implement action in `automated_actions.py`
2. Add to response logic in `response_handler.py`
3. Update configuration

### Adding New Visualizations
1. Implement plot method in `visualization.py`
2. Call from appropriate execution mode
3. Update documentation

## Technology Stack

### Core Technologies
- **Python 3.10**: Primary programming language
- **Scikit-learn**: Machine learning algorithms
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **YAML**: Configuration management

### Visualization
- **Matplotlib**: Static plotting
- **Seaborn**: Statistical visualization
- **Plotly**: Interactive plots

### Utilities
- **Joblib**: Model persistence
- **Tqdm**: Progress bars
- **Logging**: Built-in Python logging

## Future Architecture Enhancements

### Planned Improvements
1. **Microservices Architecture**: Separate components into independent services
2. **API Layer**: RESTful API for system integration
3. **Database Integration**: Persistent storage for alerts and metrics
4. **Real-time Processing**: Apache Kafka for streaming data
5. **Distributed Training**: Spark/MLlib for large-scale training
6. **Containerization**: Docker for deployment
7. **Monitoring**: Prometheus/Grafana for system monitoring

### Research Directions
1. **Deep Learning Models**: LSTM, CNN for network traffic analysis
2. **Federated Learning**: Privacy-preserving collaborative training
3. **Explainable AI**: Model interpretability for security analysts
4. **AutoML**: Automated model selection and hyperparameter tuning

## Architecture Documentation Standards

### Code Documentation
- All classes have docstrings explaining purpose and usage
- Complex methods have inline comments
- Type hints used where applicable

### Component Documentation
- Each module has a dedicated section in this document
- Data flows are explicitly documented
- Dependencies are clearly specified

### Update Process
- Architecture updates require documentation updates
- Major changes require architectural review
- Version tracking for architectural decisions