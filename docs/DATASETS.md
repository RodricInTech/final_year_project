# Dataset Guide

This document provides comprehensive information about the datasets used in the Adaptive Cyber Defense System (ACDS), including download instructions, data format, preprocessing requirements, and usage guidelines.

## Supported Datasets

The ACDS currently supports two major network intrusion detection datasets:

1. **NSL-KDD** - Improved version of the KDD Cup 99 dataset
2. **CIC-IDS2017** - Contemporary dataset with realistic network traffic

## NSL-KDD Dataset

### Overview

The NSL-KDD dataset is an improved version of the original KDD Cup 99 dataset, addressing several inherent problems in the original dataset. It's widely used for benchmarking intrusion detection systems.

### Key Characteristics

- **Total Records**: 125,973 training + 22,544 test records
- **Features**: 41 network traffic features
- **Classes**: 5 classes (Normal + 4 attack types)
- **Format**: Text file with comma-separated values
- **Year**: 2009 (improved from 1999 KDD Cup dataset)

### Attack Categories

| Category | Description | Examples |
|----------|-------------|----------|
| **Normal** | Benign network traffic | Normal HTTP, FTP, email traffic |
| **DoS** | Denial of Service attacks | SYN flood, UDP flood, Smurf |
| **Probe** | Surveillance and probing | Port scanning, Ping sweep |
| **U2R** | User to Root attacks | Buffer overflow, Rootkit |
| **R2L** | Remote to Local attacks | Password guessing, FTP write |

### Feature Types

The 41 features are categorized into three types:

#### Basic Features (9 features)
- `duration`: Length of connection
- `protocol_type`: Protocol type (tcp, udp, icmp)
- `service`: Network service (http, ftp, etc.)
- `flag`: Connection status flag
- `src_bytes`: Data from source to destination
- `dst_bytes`: Data from destination to source
- `land`: 1 if connection is from/to same host/port
- `wrong_fragment`: Number of wrong fragments
- `urgent`: Number of urgent packets

#### Content Features (13 features)
- `hot`: Number of "hot" indicators
- `num_failed_logins`: Failed login attempts
- `logged_in`: 1 if successfully logged in
- `num_compromised`: Number of compromised conditions
- `root_shell`: 1 if root shell is obtained
- `su_attempted`: 1 if "su" command attempted
- `num_root`: Number of root accesses
- `num_file_creations`: Number of file creations
- `num_shells`: Number of shell prompts
- `num_access_files`: Number of operations on access files
- `num_outbound_cmds`: Number of outbound commands
- `is_host_login`: 1 if login is host login
- `is_guest_login`: 1 if login is guest login

#### Traffic Features (19 features)
- **Same host features** (10 features): Statistics for connections to same host
- **Same service features** (9 features): Statistics for connections to same service

### Download Instructions

#### Official Source

1. Visit the [NSL-KDD official page](https://www.unb.ca/cic/datasets/nsl.html)
2. Download the following files:
   - `KDDTrain+.txt` (Training set)
   - `KDDTest+.txt` (Test set)
   - `KDDTrain+_20Percent.txt` (20% training subset - optional)

#### Alternative Sources

- [Kaggle NSL-KDD Dataset](https://www.kaggle.com/datasets/hassan06/nslkdd)
- [GitHub repositories](https://github.com/search?q=NSL-KDD+dataset)

#### Using wget

```bash
cd data/raw
wget https://www.unb.ca/cic/datasets/nsl.zip
unzip nsl.zip
```

### File Format

The NSL-KDD dataset files are in text format with:

- **Delimiter**: Comma-separated values
- **Header**: No header row (first row is data)
- **Target Variable**: Last column (attack type label)
- **Missing Values**: None (dataset is complete)

**Sample Data Format**:
```
0,tcp,http,SF,181,5450,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,8,8,0.00,0.00,0.00,0.00,1.00,0.00,0.00,0,0,0.00,0.00,0.00,0.00,0.00,0.00,0.00,normal
0,tcp,http,SF,239,486,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,8,8,0.00,0.00,0.00,0.00,1.00,0.00,0.00,0,0,0.00,0.00,0.00,0.00,0.00,0.00,0.00,normal
```

### Configuration

Update `config/params.yaml` for NSL-KDD:

```yaml
data:
  train_path: "data/raw/KDDTrain+.txt"
  test_path: "data/raw/KDDTest+.txt"
  dataset_type: "NSL-KDD"
  delimiter: ","
  header: false
```

### Preprocessing Requirements

NSL-KDD requires specific preprocessing steps:

1. **Column Headers**: The dataset has no headers, so columns must be named manually
2. **Categorical Encoding**: `protocol_type`, `service`, and `flag` are categorical
3. **Label Encoding**: Attack labels need to be encoded to numerical values
4. **Feature Scaling**: Numerical features need normalization

### Sample Distribution

#### Training Set Distribution
- **Normal**: ~67% of records
- **DoS**: ~23% of records
- **Probe**: ~5% of records
- **U2R**: ~0.5% of records
- **R2L**: ~4.5% of records

#### Test Set Distribution
- **Normal**: ~43% of records
- **DoS**: ~22% of records
- **Probe**: ~15% of records
- **U2R**: ~0.3% of records
- **R2L**: ~19.7% of records

**Note**: The test set has a different distribution than training set, making it more challenging.

### Usage Examples

#### Load NSL-KDD Dataset

```python
import pandas as pd
import numpy as np

# Define column names (since dataset has no header)
columns = [
    'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
    'land', 'wrong_fragment', 'urgent', 'hot', 'num_failed_logins', 'logged_in',
    'num_compromised', 'root_shell', 'su_attempted', 'num_root', 'num_file_creations',
    'num_shells', 'num_access_files', 'num_outbound_cmds', 'is_host_login',
    'is_guest_login', 'count', 'srv_count', 'serror_rate', 'srv_serror_rate',
    'rerror_rate', 'srv_rerror_rate', 'same_srv_rate', 'diff_srv_rate',
    'srv_diff_host_rate', 'dst_host_count', 'dst_host_srv_count',
    'dst_host_same_srv_rate', 'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate', 'dst_host_serror_rate', 'dst_host_srv_serror_rate',
    'dst_host_rerror_rate', 'dst_host_srv_rerror_rate', 'label'
]

# Load training data
train_df = pd.read_csv('data/raw/KDDTrain+.txt', names=columns, header=None)

# Load test data
test_df = pd.read_csv('data/raw/KDDTest+.txt', names=columns, header=None)

print(f"Training samples: {len(train_df)}")
print(f"Test samples: {len(test_df)}")
print(f"Features: {len(columns) - 1}")
```

#### Preprocess NSL-KDD

```python
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Encode categorical features
categorical_cols = ['protocol_type', 'service', 'flag']
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    train_df[col] = le.fit_transform(train_df[col].astype(str))
    test_df[col] = le.transform(test_df[col].astype(str))
    label_encoders[col] = le

# Encode labels
label_encoder = LabelEncoder()
train_df['label'] = label_encoder.fit_transform(train_df['label'])
test_df['label'] = label_encoder.transform(test_df['label'])

# Separate features and target
X_train = train_df.drop('label', axis=1)
y_train = train_df['label']
X_test = test_df.drop('label', axis=1)
y_test = test_df['label']

# Scale features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
```

## CIC-IDS2017 Dataset

### Overview

The CIC-IDS2017 dataset is a contemporary intrusion detection dataset that contains realistic network traffic with benign and malicious traffic. It includes multiple attack types reflecting real-world scenarios.

### Key Characteristics

- **Total Records**: ~2.8 million records across multiple files
- **Features**: 78+ network traffic features
- **Classes**: Benign + 15 attack types
- **Format**: CSV files with headers
- **Year**: 2017
- **Duration**: 5 days of network traffic capture

### Attack Categories

| Category | Description | Examples |
|----------|-------------|----------|
| **Benign** | Normal network traffic | HTTP, HTTPS, DNS, email |
| **DoS/DDoS** | Denial of Service attacks | DoS Hulk, DoS GoldenEye, DDoS |
| **PortScan** | Network reconnaissance | Port scanning, host discovery |
| **Botnet** | Botnet activities | Botnet traffic patterns |
| **Infiltration** | Intrusion attempts | FTP, SSH brute force |
| **Web Attacks** | Web application attacks | SQL injection, XSS |
| **Brute Force** | Password cracking attempts | SSH, FTP brute force |

### Feature Types

The CIC-IDS2017 dataset includes 78+ features:

#### Flow Features
- `Flow ID`: Unique flow identifier
- `Source IP`, `Destination IP`: IP addresses
- `Source Port`, `Destination Port`: Port numbers
- `Protocol`: Protocol type (TCP, UDP, ICMP)
- `Timestamp`: Flow timestamp
- `Flow Duration`: Duration of flow

#### Packet Statistics
- `Total Fwd Packets`, `Total Backward Packets`: Packet counts
- `Total Length of Fwd Packets`, `Total Length of Bwd Packets`: Byte counts
- `Fwd Packet Length Max`, `Fwd Packet Length Min`: Packet size statistics
- `Bwd Packet Length Max`, `Bwd Packet Length Min`: Packet size statistics

#### Flow Statistics
- `Flow Bytes/s`, `Flow Packets/s`: Flow rates
- `Flow IAT Mean`, `Flow IAT Std`: Inter-arrival time statistics
- `Fwd IAT Mean`, `Fwd IAT Std`: Forward inter-arrival time
- `Bwd IAT Mean`, `Bwd IAT Std`: Backward inter-arrival time

#### TCP-Specific Features
- `Fwd Header Length`, `Bwd Header Length`: Header sizes
- `Fwd Packets/s`, `Bwd Packets/s`: Packet rates
- `Min Packet Length`, `Max Packet Length`: Size extremes
- `Packet Length Mean`, `Packet Length Std`: Size statistics

#### Behavioral Features
- `PSH Flag Count`, `URG Flag Count`: TCP flag counts
- `FIN Flag Count`, `SYN Flag Count`: TCP flag counts
- `RST Flag Count`, `ECE Flag Count`: TCP flag counts
- `Down/Up Ratio`: Traffic ratio
- `Average Packet Size`: Mean packet size

### Download Instructions

#### Official Source

1. Visit the [CIC-IDS2017 official page](https://www.unb.ca/cic/datasets/ids-2017.html)
2. Download the CSV files for different days:
   - `Monday-WorkingHours.pcap_ISCX.csv`
   - `Tuesday-WorkingHours.pcap_ISCX.csv`
   - `Wednesday-WorkingHours.pcap_ISCX.csv`
   - `Thursday-WorkingHours-Morning.pcap_ISCX.csv`
   - `Thursday-WorkingHours-Afternoon.pcap_ISCX.csv`
   - `Friday-WorkingHours-Morning.pcap_ISCX.csv`
   - `Friday-WorkingHours-Afternoon.pcap_ISCX.csv`

#### Alternative Sources

- [Kaggle CIC-IDS2017 Dataset](https://www.kaggle.com/datasets/cicdataset/cicids2017)
- [Google Drive mirror](https://drive.google.com/drive/folders/1eRXsnLqJp8KbJNrqA4KbIsKj4Xe8j8n)

#### Using wget

```bash
cd data/raw
# Individual files
wget https://www.unb.ca/cic/datasets/ids-2017/Monday-WorkingHours.pcap_ISCX.csv
wget https://www.unb.ca/cic/datasets/ids-2017/Tuesday-WorkingHours.pcap_ISCX.csv
# ... etc
```

### File Format

The CIC-IDS2017 dataset files are in CSV format with:

- **Delimiter**: Comma-separated values
- **Header**: Yes (first row contains column names)
- **Target Variable**: `Label` column
- **Missing Values**: Some missing values (marked as NaN or empty)

**Sample Data Format**:
```csv
Flow ID,Source IP,Source Port,Destination IP,Destination Port,Protocol,Timestamp,Flow Duration,Total Fwd Packets,Total Backward Packets,...
3.0.0.0-10.0.0.1-123-456-123-TCP,192.168.1.1,12345,10.0.0.1,80,TCP,2017-08-01 00:00:00,100,5,3,...
```

### Configuration

Update `config/params.yaml` for CIC-IDS2017:

```yaml
data:
  train_path: "data/raw/Monday-WorkingHours.pcap_ISCX.csv"
  test_path: "data/raw/Tuesday-WorkingHours.pcap_ISCX.csv"
  dataset_type: "CIC-IDS2017"
  delimiter: ","
  header: true
```

### Preprocessing Requirements

CIC-IDS2017 requires specific preprocessing steps:

1. **IP Address Handling**: IP addresses need to be encoded or removed
2. **Timestamp Processing**: Convert timestamps to numerical features
3. **Missing Value Handling**: Handle missing values in dataset
4. **Feature Selection**: Many features may be irrelevant or redundant
5. **Label Encoding**: Convert attack labels to numerical values
6. **Data Type Conversion**: Ensure proper data types for features

### Sample Distribution

#### Monday (Benign Traffic)
- **Benign**: ~100% of records
- **Purpose**: Baseline for normal traffic patterns

#### Tuesday (DoS/DDoS)
- **Benign**: ~97% of records
- **DoS/DDoS**: ~3% of records

#### Wednesday (Botnet)
- **Benign**: ~96% of records
- **Botnet**: ~4% of records

#### Thursday (Infiltration)
- **Benign**: ~99% of records
- **Infiltration**: ~1% of records

#### Friday (Web Attacks, DDoS, Botnet)
- **Benign**: ~95% of records
- **Various Attacks**: ~5% of records

### Usage Examples

#### Load CIC-IDS2017 Dataset

```python
import pandas as pd

# Load Monday data (mostly benign)
monday_df = pd.read_csv('data/raw/Monday-WorkingHours.pcap_ISCX.csv')

# Load Tuesday data (contains DoS attacks)
tuesday_df = pd.read_csv('data/raw/Tuesday-WorkingHours.pcap_ISCX.csv')

# Combine for training
train_df = pd.concat([monday_df, tuesday_df])

print(f"Total samples: {len(train_df)}")
print(f"Features: {len(train_df.columns)}")
print(f"Attack types: {train_df['Label'].unique()}")
```

#### Preprocess CIC-IDS2017

```python
from sklearn.preprocessing import LabelEncoder, StandardScaler
import numpy as np

# Handle missing values
train_df = train_df.replace([np.inf, -np.inf], np.nan)
train_df = train_df.fillna(train_df.mean())

# Remove non-numeric columns (IP addresses, Flow ID)
cols_to_remove = ['Flow ID', 'Source IP', 'Destination IP', 'Timestamp']
train_df = train_df.drop(columns=cols_to_remove)

# Encode protocol type if present
if 'Protocol' in train_df.columns:
    le = LabelEncoder()
    train_df['Protocol'] = le.fit_transform(train_df['Protocol'].astype(str))

# Encode labels
label_encoder = LabelEncoder()
train_df['Label'] = label_encoder.fit_transform(train_df['Label'].astype(str))

# Separate features and target
X_train = train_df.drop('Label', axis=1)
y_train = train_df['Label']

# Scale features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
```

## Dataset Comparison

### NSL-KDD vs CIC-IDS2017

| Feature | NSL-KDD | CIC-IDS2017 |
|---------|---------|-------------|
| **Year** | 2009 | 2017 |
| **Records** | ~148K | ~2.8M |
| **Features** | 41 | 78+ |
| **Attack Types** | 5 categories | 15+ types |
| **Format** | Text, no header | CSV, with header |
| **Realism** | Moderate | High |
| **Size** | Small (~20MB) | Large (~1GB+) |
| **Processing** | Simple | Complex |
| **Contemporary** | No | Yes |

### When to Use Each Dataset

#### Use NSL-KDD When:
- Quick prototyping and testing
- Limited computational resources
- Benchmarking against existing research
- Learning intrusion detection basics
- Fast iteration and development

#### Use CIC-IDS2017 When:
- Realistic evaluation scenarios
- Contemporary attack patterns
- Research and publication
- Production system development
- Comprehensive evaluation

## Custom Datasets

### Using Custom Datasets

The ACDS can be adapted to work with custom datasets by following these guidelines:

### Required Dataset Format

Your custom dataset should have:

1. **Tabular Format**: CSV or text file with rows as samples
2. **Features**: Numerical or categorical features
3. **Target Variable**: Label column (can be binary or multi-class)
4. **Consistent Format**: Same format for training and test sets

### Minimum Requirements

- **Samples**: At least 1000 samples (more recommended)
- **Features**: At least 5 features
- **Classes**: At least 2 classes (binary classification)
- **Quality**: Minimal missing values, consistent labeling

### Integration Steps

1. **Prepare Dataset**
   ```python
   # Ensure your dataset is in CSV format
   custom_train.csv
   custom_test.csv
   ```

2. **Update Configuration**
   ```yaml
   data:
     train_path: "data/raw/custom_train.csv"
     test_path: "data/raw/custom_test.csv"
     dataset_type: "custom"
     header: true  # Set based on your dataset
   ```

3. **Preprocess Data**
   ```python
   # Modify preprocessing if needed
   from src.preprocessing.data_preprocessor import DataPreprocessor
   
   preprocessor = DataPreprocessor()
   data = preprocessor.preprocess(
       train_path="data/raw/custom_train.csv",
       test_path="data/raw/custom_test.csv",
       feature_selection=True,
       n_features=20  # Adjust based on your dataset
   )
   ```

4. **Train Models**
   ```bash
   python main.py --mode train
   ```

### Custom Dataset Example

```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Load your custom data
df = pd.read_csv('my_network_data.csv')

# Ensure required columns
# Features should be all columns except the label
# Label should be named 'label' or 'Label'

# If label column has different name, rename it
df = df.rename(columns={'target': 'label'})

# Split into train/test
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

# Save to required locations
train_df.to_csv('data/raw/custom_train.csv', index=False)
test_df.to_csv('data/raw/custom_test.csv', index=False)

# Update config and run ACDS
```

## Data Quality Guidelines

### Data Quality Checklist

- [ ] **No Missing Values**: Handle missing data appropriately
- [ ] **Consistent Labels**: Labels are consistent across train/test
- [ ] **Proper Types**: Data types are appropriate for features
- [ ] **No Duplicates**: Remove duplicate samples if needed
- [ ] **Balanced Classes**: Address class imbalance if severe
- [ ] **Feature Relevance**: Features are relevant to detection task
- [ ] **Sufficient Samples**: Enough samples for model training

### Common Data Issues

#### Class Imbalance

**Problem**: One class dominates the dataset (e.g., 99% normal, 1% attacks)

**Solutions**:
```python
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler

# Oversample minority class
smote = SMOTE()
X_resampled, y_resampled = smote.fit_resample(X, y)

# Undersample majority class
undersample = RandomUnderSampler()
X_resampled, y_resampled = undersample.fit_resample(X, y)
```

#### Missing Values

**Problem**: Dataset contains missing or null values

**Solutions**:
```python
# Drop rows with missing values
df = df.dropna()

# Fill with mean/median
df = df.fillna(df.mean())

# Fill with mode (for categorical)
df = df.fillna(df.mode().iloc[0])
```

#### Inconsistent Labels

**Problem**: Labels have different formats or typos

**Solutions**:
```python
# Standardize labels
df['label'] = df['label'].str.lower().str.strip()

# Map to consistent format
label_mapping = {
    'normal': 'normal',
    'benign': 'normal',
    'attack': 'malicious',
    'malware': 'malicious'
}
df['label'] = df['label'].map(label_mapping)
```

## Dataset Storage and Management

### Storage Best Practices

1. **Use Consistent Directory Structure**
   ```
   data/
   ├── raw/
   │   ├── NSL-KDD/
   │   │   ├── KDDTrain+.txt
   │   │   └── KDDTest+.txt
   │   └── CIC-IDS2017/
   │       ├── Monday-WorkingHours.pcap_ISCX.csv
   │       └── Tuesday-WorkingHours.pcap_ISCX.csv
   └── processed/
       ├── nsl_kdd_processed.csv
       └── cic_ids2017_processed.csv
   ```

2. **Compress Large Datasets**
   ```bash
   # Compress to save space
   gzip data/raw/CIC-IDS2017/*.csv
   
   # Decompress when needed
   gunzip data/raw/CIC-IDS2017/*.csv.gz
   ```

3. **Version Control Datasets**
   ```bash
   # Keep original dataset versions
   cp data/raw/KDDTrain+.txt data/raw/KDDTrain+.txt.original
   ```

### Dataset Documentation

Document your datasets with a README:

```markdown
# Dataset Information

## NSL-KDD
- **Source**: https://www.unb.ca/cic/datasets/nsl.html
- **Download Date**: 2024-01-15
- **Version**: NSL-KDD
- **Size**: 18.4 MB
- **Records**: 148,517

## Preprocessing Applied
- Missing value handling: None (no missing values)
- Categorical encoding: Label encoding
- Feature scaling: StandardScaler
- Feature selection: Mutual information, 20 features

## Known Issues
- Test set has different class distribution
- Some attack types are rare in test set
```

## Dataset Citation and Licensing

### NSL-KDD Citation

```bibtex
@article{tavallaee2009improved,
  title={A detailed analysis of the KDD CUP 99 data set},
  author={Tavallaee, Mahbod and Bagheri, Ebrahim and Lu, Wei and Ghorbani, Ali A},
  journal={IEEE Symposium on Computational Intelligence for Security and Defense Applications},
  year={2009}
}
```

### CIC-IDS2017 Citation

```bibtex
@article{sharafaldin2018tuned,
  title={Tuned ITM-R: Toward generating a new intrusion detection dataset},
  author={Sharafaldin, Iman and Lashkari, Arash Habibi and Ghorbani, Ali A},
  journal={Proceedings of the 4th International Conference on Information Systems Security and Privacy},
  year={2018}
}
```

### Licensing

- **NSL-KDD**: Academic use, no commercial restrictions
- **CIC-IDS2017**: Academic use, cite original paper
- **Custom Datasets**: Follow your data source licensing

## Troubleshooting Dataset Issues

### Common Dataset Problems

#### Issue: "File not found"

**Solution**:
```bash
# Check file exists
ls -la data/raw/

# Verify file permissions
chmod 644 data/raw/KDDTrain+.txt

# Check path in configuration
cat config/params.yaml | grep train_path
```

#### Issue: "Header parsing error"

**Solution**:
```yaml
# Check if dataset has header
data:
  header: true  # or false based on dataset
```

#### Issue: "Memory error loading dataset"

**Solution**:
```python
# Load in chunks
chunk_size = 10000
chunks = pd.read_csv('large_dataset.csv', chunksize=chunk_size)
df = pd.concat(chunks)
```

#### Issue: "Feature mismatch between train/test"

**Solution**:
```python
# Ensure same features
train_features = set(train_df.columns)
test_features = set(test_df.columns)

if train_features != test_features:
    print("Features differ:", train_features.symmetric_difference(test_features))
```

## Additional Resources

- [NSL-KDD Official Page](https://www.unb.ca/cic/datasets/nsl.html)
- [CIC-IDS2017 Official Page](https://www.unb.ca/cic/datasets/ids-2017.html)
- [Network Security Dataset Collection](https://www.unb.ca/cic/datasets/)
- [Kaggle Security Datasets](https://www.kaggle.com/datasets?search=security)
- [Configuration Guide](CONFIGURATION.md) - Dataset configuration parameters
- [Installation Guide](INSTALLATION.md) - Dataset setup instructions