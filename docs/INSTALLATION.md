# Installation Guide

This guide provides step-by-step instructions for setting up the Adaptive Cyber Defense System (ACDS) on your system.

## Prerequisites

- **Operating System**: Linux, macOS, or Windows
- **Python**: Version 3.10.12 or higher
- **Disk Space**: At least 5 GB for datasets and models
- **Memory**: Minimum 8 GB RAM (16 GB recommended)

## Step 1: Clone or Navigate to Project

If you have the project repository:

```bash
cd /home/rodric-chadza/Documents/all_projects/final_year_project
```

## Step 2: Create Virtual Environment (Recommended)

Creating a virtual environment is highly recommended to avoid dependency conflicts.

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## Step 3: Install Dependencies

Install all required Python packages from the requirements file:

```bash
pip install -r requirements.txt
```

### Requirements Breakdown

The `requirements.txt` includes:

**Core Libraries:**
- `python==3.10.12` - Python interpreter
- `numpy==1.24.3` - Numerical computing
- `pandas==2.0.3` - Data manipulation
- `scipy==1.11.1` - Scientific computing

**Machine Learning:**
- `scikit-learn==1.3.0` - ML algorithms
- `imbalanced-learn==0.11.0` - Handling imbalanced datasets

**Visualization:**
- `matplotlib==3.7.2` - Plotting
- `seaborn==0.12.2` - Statistical visualization
- `plotly==5.15.0` - Interactive plots

**Jupyter:**
- `jupyter==1.0.0` - Notebook interface
- `ipykernel==6.25.2` - Jupyter kernel
- `notebook==6.5.5` - Notebook server

**Utilities:**
- `pyyaml==6.0.1` - YAML configuration
- `tqdm==4.66.1` - Progress bars
- `joblib==1.3.2` - Model persistence

**Optional:**
- `scapy==2.5.0` - Network packet analysis

### Troubleshooting Installation

If you encounter dependency conflicts, try:

```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

For specific package issues, install individually:

```bash
pip install scikit-learn==1.3.0
pip install pandas==2.0.3
# etc.
```

## Step 4: Create Directory Structure

Create the necessary directories for data, results, and models:

```bash
# Create data directories
mkdir -p data/raw
mkdir -p data/processed

# Create results directories
mkdir -p results/models
mkdir -p results/logs
mkdir -p results/plots
mkdir -p results/reports
```

Or use the provided script:

```bash
python -c "
from pathlib import Path
directories = [
    'data/raw',
    'data/processed', 
    'results/models',
    'results/logs',
    'results/plots',
    'results/reports'
]
for directory in directories:
    Path(directory).mkdir(parents=True, exist_ok=True)
    print(f'Created: {directory}')
"
```

## Step 5: Download Datasets

### NSL-KDD Dataset

1. Visit the [NSL-KDD official page](https://www.unb.ca/cic/datasets/nsl.html)
2. Download the following files:
   - `KDDTrain+.txt` (Training set)
   - `KDDTest+.txt` (Test set)
3. Place them in `data/raw/` directory

### CIC-IDS2017 Dataset

1. Visit the [CIC-IDS2017 official page](https://www.unb.ca/cic/datasets/ids-2017.html)
2. Download the CSV files for different attack scenarios
3. Place them in `data/raw/` directory

### Alternative Download Methods

**Using wget (Linux/macOS):**

```bash
# NSL-KDD
cd data/raw
wget https://www.unb.ca/cic/datasets/nsl.zip
unzip nsl.zip
```

**Using curl:**

```bash
cd data/raw
curl -O https://www.unb.ca/cic/datasets/nsl.zip
unzip nsl.zip
```

## Step 6: Configure System

### Update Configuration Files

Edit the configuration files to match your system:

#### config/paths.yaml

Update the paths to match your dataset locations:

```yaml
paths:
  raw_data: "data/raw"
  processed_data: "data/processed"
  models: "results/models"
  logs: "results/logs"
  plots: "results/plots"
  results: "results/reports"
```

#### config/params.yaml

Update dataset paths and parameters:

```yaml
data:
  train_path: "data/raw/KDDTrain+.txt"
  test_path: "data/raw/KDDTest+.txt"
  dataset_type: "NSL-KDD"  # or "CIC-IDS2017"
```

### Verify Configuration

Test that the configuration files are valid:

```bash
python -c "
import yaml
with open('config/params.yaml', 'r') as f:
    config = yaml.safe_load(f)
    print('Configuration loaded successfully')
    print(f'Dataset: {config[\"data\"][\"dataset_type\"]}')
"
```

## Step 7: Verify Installation

Run a quick verification to ensure everything is installed correctly:

```bash
python -c "
import sys
import numpy as np
import pandas as pd
import sklearn
import yaml

print(f'Python version: {sys.version}')
print(f'NumPy version: {np.__version__}')
print(f'Pandas version: {pd.__version__}')
print(f'Scikit-learn version: {sklearn.__version__}')
print('All dependencies installed successfully!')
"
```

## Step 8: Test Basic Functionality

Run a quick test to ensure the system can import all modules:

```bash
python -c "
import sys
sys.path.append('.')
from src.preprocessing.data_preprocessor import DataPreprocessor
from src.models.detection_models import DetectionModels
from src.simulation.attack_simulator import AttackSimulator
from src.response.response_handler import ResponseHandler
from src.utils.logger import setup_logging
print('All modules imported successfully!')
"
```

## Step 9: Run First Test

Execute a simple training run to verify the complete setup:

```bash
python main.py --mode train --verbose
```

If successful, you should see:
- Configuration loading messages
- Data preprocessing progress
- Model training progress
- Performance metrics output
- Results saved to `results/` directory

## Troubleshooting

### Common Issues

**Issue: Module not found errors**
```bash
# Solution: Ensure you're in the project directory
cd /home/rodric-chadza/Documents/all_projects/final_year_project
# Add project to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

**Issue: Permission denied errors**
```bash
# Solution: Change directory permissions
chmod -R 755 data/
chmod -R 755 results/
```

**Issue: YAML parsing errors**
```bash
# Solution: Validate YAML syntax
python -c "import yaml; yaml.safe_load(open('config/params.yaml'))"
```

**Issue: Dataset not found**
```bash
# Solution: Verify dataset paths in config/params.yaml
ls -la data/raw/
```

**Issue: Memory errors during training**
```bash
# Solution: Reduce batch size or use smaller dataset subset
# Edit config/params.yaml to adjust parameters
```

### Platform-Specific Issues

**Windows:**
- Use `\\` or `/` for file paths in configuration
- Install Visual C++ Redistributable if sklearn fails
- Use Git Bash or WSL for better compatibility

**macOS:**
- Install Xcode Command Line Tools if compilation fails
- Use Homebrew for Python if system Python causes issues

**Linux:**
- Install build dependencies: `sudo apt-get install build-essential`
- Install Python headers: `sudo apt-get install python3-dev`

## Post-Installation

### Optional: Set Up Jupyter Notebook

For interactive exploration:

```bash
jupyter notebook
```

### Optional: Set Up Git

If you want to version control your project:

```bash
git init
git add .
git commit -m "Initial ACDS setup"
```

### Optional: Create Launcher Script

Create a convenient launcher script:

```bash
echo '#!/bin/bash
cd /home/rodric-chadza/Documents/all_projects/final_year_project
source venv/bin/activate
python main.py "$@"' > run_acds.sh
chmod +x run_acds.sh
```

Now you can run:
```bash
./run_acds.sh --mode all
```

## Next Steps

After successful installation:

1. Review [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system structure
2. Read [CONFIGURATION.md](CONFIGURATION.md) to customize parameters
3. Follow [USAGE.md](USAGE.md) for detailed usage instructions
4. Check [DATASETS.md](DATASETS.md) for dataset-specific information
5. Run the test suite using [TESTING.md](TESTING.md)

## Support

If you encounter issues not covered in this guide:

1. Check the error logs in `results/logs/`
2. Verify all dependencies are correctly installed
3. Ensure configuration files are properly formatted
4. Check that datasets are in the correct location

## Uninstallation

To remove the system:

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv

# Remove project directory (if desired)
cd ..
rm -rf final_year_project
```

Note: This will not remove globally installed Python packages. To remove them:

```bash
pip uninstall -r requirements.txt -y
```