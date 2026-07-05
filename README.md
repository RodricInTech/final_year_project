# Lightweight Adaptive Cyber Defense System (ACDS)

**A Next-Generation Framework for Intelligent Threat Detection and Resilient Incident Response in Resource-Constrained Environments**

---

##  **About the Project**
The **Lightweight Adaptive Cyber Defense System (ACDS)** is a **simulation-based research project** designed to improve threat detection and response in **resource-constrained environments** (e.g., Malawi). It combines **fundamental machine learning techniques** (Random Forest, Isolation Forest, etc.) with a **simple adaptive mechanism** (dynamic thresholding) to detect anomalies and respond to evolving cyber threats **efficiently and affordably**.

###  **Key Features**
**Lightweight Design**: Optimized for low computational requirements (runs on standard hardware).
**Adaptive Mechanism**: Dynamically adjusts detection thresholds based on evolving network traffic.
**Benchmark Datasets**: Evaluated on **NSL-KDD** and **CIC-IDS2017** datasets.
**Automated Response**: Simulates basic actions (e.g., IP flagging, alert generation).
**Performance Metrics**: Measures **accuracy, precision, recall, F1-score, and false positive rate**.

---

## **Folder Structure**
```plaintext
adaptive-cyber-defense-system/
│
├── data/                          # Raw and processed datasets
│   ├── raw/                       # Original datasets (NSL-KDD, CIC-IDS2017)
│   ├── processed/                 # Cleaned and feature-engineered datasets
│   └── README.md                  # Dataset descriptions and preprocessing steps
│
├── notebooks/                     # Jupyter Notebooks for exploration and analysis
│   ├── 01_data_exploration.ipynb  # Initial data exploration
│   ├── 02_data_preprocessing.ipynb # Data cleaning and feature selection
│   ├── 03_model_development.ipynb # Model training and adaptive component
│   ├── 04_simulation_testing.ipynb # Attack simulation and testing
│   └── 05_analysis_results.ipynb   # Performance analysis and visualizations
│
├── src/                           # Source code for the ACDS system
│   ├── preprocessing/             # Data preprocessing scripts
│   ├── models/                    # Machine learning models and adaptive logic
│   ├── simulation/                # Attack simulation and testing scripts
│   ├── response/                  # Automated response mechanisms
│   └── utils/                     # Utility scripts (logging, metrics, visualization)
│
├── config/                        # Configuration files
│   ├── params.yaml                # Hyperparameters for models
│   └── paths.yaml                 # File paths for datasets and outputs
│
├── results/                       # Outputs and results
│   ├── models/                    # Saved trained models
│   ├── logs/                      # Experiment logs
│   ├── plots/                     # Generated visualizations
│   └── reports/                   # Performance reports
│
├── docs/                          # Documentation
│   ├── proposal.pdf               # Research proposal
│   └── architecture_diagram.png   # Conceptual framework diagram
│
├── tests/                         # Unit and integration tests
│
├── requirements.txt               # Python dependencies
├── .gitignore                     # Files/folders to ignore in version control
└── README.md                      # This fil