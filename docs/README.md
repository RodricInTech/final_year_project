# Adaptive Cyber Defense System (ACDS)

A machine learning-based intrusion detection system that uses adaptive detection mechanisms to identify and respond to cyber threats in real-time. The system leverages the NSL-KDD and CIC-IDS2017 datasets for training and evaluation.

## 🎯 Overview

The ACDS provides a comprehensive solution for network intrusion detection with the following key capabilities:

- **Multi-Model Detection**: Supports multiple ML algorithms including Random Forest, Decision Tree, K-Nearest Neighbors, and Isolation Forest
- **Adaptive Thresholding**: Dynamic threshold adjustment using Exponentially Weighted Moving Average (EWMA) for optimized detection
- **Real-time Response**: Automated threat response system with configurable actions
- **Attack Simulation**: Built-in simulator for DoS, Probe, R2L, and U2R attack scenarios
- **Comprehensive Pipeline**: End-to-end workflow from data preprocessing to model evaluation
- **Visualization**: Rich plotting capabilities for model comparison, confusion matrices, and simulation results
- **Modular Architecture**: Clean separation of concerns with preprocessing, modeling, simulation, and response modules

## 📚 Documentation

- [Installation Guide](INSTALLATION.md) - Setup and installation instructions
- [Architecture](ARCHITECTURE.md) - System architecture and component details
- [Configuration](CONFIGURATION.md) - Configuration parameters and settings
- [Usage Guide](USAGE.md) - Detailed usage instructions and examples
- [Containerization](CONTAINERIZATION.md) - Docker and container setup for running the project
- [Datasets](DATASETS.md) - Dataset information and preparation
- [Testing](TESTING.md) - Testing guidelines and procedures
- [Contributing](CONTRIBUTING.md) - Contribution guidelines

## 🚀 Quick Start

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Download datasets**
   - Place NSL-KDD and CIC-IDS2017 datasets in `data/raw/`
   - Update paths in `config/params.yaml`

3. **Run the system**
   ```bash
   python main.py --mode all
   ```

## 🏗️ Architecture

The ACDS follows a modular architecture with these core components:

- **Preprocessing** (`src/preprocessing/`): Data cleaning, feature selection, normalization, and encoding
- **Models** (`src/models/`): Detection models, ensemble methods, and adaptive components
- **Simulation** (`src/simulation/`): Attack generation and performance testing
- **Response** (`src/response/`): Automated threat response and alert handling
- **Utils** (`src/utils/`): Logging, metrics calculation, and visualization

For detailed architecture information, see [ARCHITECTURE.md](ARCHITECTURE.md).

## 📋 Requirements

- Python 3.10.12
- See `requirements.txt` for complete dependency list

## � Basic Usage

Run the complete pipeline:
```bash
python main.py --mode all
```

Individual modes:
```bash
python main.py --mode train    # Train and evaluate models
python main.py --mode test     # Test against attack scenarios
python main.py --mode simulate # Run real-time simulation
```

For detailed usage instructions, see [USAGE.md](USAGE.md).

## 📁 Project Structure

```
final_year_project/
├── config/              # Configuration files
├── data/                # Raw and processed datasets
├── docs/                # Documentation
├── results/             # Models, logs, plots, and reports
├── src/                 # Source code modules
├── tests/               # Test suite
├── main.py             # Main execution script
└── requirements.txt    # Python dependencies
```

## � Datasets

The system supports two major datasets:
- **NSL-KDD**: Improved version of KDD Cup 99 dataset
- **CIC-IDS2017**: Realistic network traffic with multiple attack types

For detailed dataset information, see [DATASETS.md](DATASETS.md).

## 🧪 Testing

Run the test suite:
```bash
python -m pytest tests/
```

For testing guidelines, see [TESTING.md](TESTING.md).

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📝 License

This project is part of a final year project for academic purposes.

## 👨‍💻 Author

Final Year Project - Adaptive Cyber Defense System

## 🙏 Acknowledgments

- NSL-KDD Dataset: University of New Brunswick
- CIC-IDS2017 Dataset: Canadian Institute for Cybersecurity
- Scikit-learn: Machine learning library
- All open-source contributors

---

**Note**: Ensure proper dataset licensing and citation when using this system for research or commercial purposes.