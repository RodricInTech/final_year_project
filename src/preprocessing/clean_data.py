import pandas as pd
import numpy as np
import yaml
import os
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler

# Load configuration
with open("config/params.yaml", "r") as f:
    config = yaml.safe_load(f)

# Set paths
RAW_DATA_PATH = Path(config["paths"]["raw_data"])
PROCESSED_DATA_PATH = Path(config["paths"]["processed_data"])
PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)


def load_data(dataset_name: str) -> pd.DataFrame:
    """Load dataset from raw data directory."""
    file_path = RAW_DATA_PATH / f"{dataset_name}.csv"
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset {dataset_name} not found in {RAW_DATA_PATH}")
    return pd.read_csv(file_path)


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values in the dataset."""
    # Drop columns with >50% missing values
    df = df.dropna(axis=1, thresh=0.5 * len(df))

    # Fill remaining missing values with median (numerical) or mode (categorical)
    for col in df.columns:
        if df[col].dtype in ["int64", "float64"]:
            df[col].fillna(df[col].median(), inplace=True)
        else:
            df[col].fillna(df[col].mode()[0], inplace=True)
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows from the dataset."""
    return df.drop_duplicates()


def normalize_data(df: pd.DataFrame, method: str = "standard") -> pd.DataFrame:
    """Normalize numerical features."""
    numerical_cols = df.select_dtypes(include=["int64", "float64"]).columns
    if method == "standard":
        scaler = StandardScaler()
    elif method == "minmax":
        scaler = MinMaxScaler()
    else:
        raise ValueError("Normalization method must be 'standard' or 'minmax'")

    df[numerical_cols] = scaler.fit_transform(df[numerical_cols])
    return df


def save_processed_data(df: pd.DataFrame, dataset_name: str) -> None:
    """Save processed data to the processed directory."""
    output_path = PROCESSED_DATA_PATH / f"{dataset_name}_processed.csv"
    df.to_csv(output_path, index=False)
    print(f"Processed data saved to {output_path}")


def preprocess_dataset(dataset_name: str) -> None:
    """Full preprocessing pipeline for a dataset."""
    # Load data
    df = load_data(dataset_name)

    # Clean data
    df = handle_missing_values(df)
    df = remove_duplicates(df)

    # Normalize data
    df = normalize_data(df, method="standard")

    # Save processed data
    save_processed_data(df, dataset_name)


if __name__ == "__main__":
    # Example usage
    datasets = ["NSL-KDD", "CIC-IDS2017"]  # Replace with your dataset names
    for dataset in datasets:
        try:
            preprocess_dataset(dataset)
        except Exception as e:
            print(f"Error processing {dataset}: {e}")
