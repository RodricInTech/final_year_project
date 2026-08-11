"""
Data Preprocessor - Main preprocessing pipeline for ACDS
"""

import pandas as pd
import numpy as np
import yaml
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder

from .clean_data import load_data, handle_missing_values, remove_duplicates, normalize_data
from .feature_selection import select_features
from .normalize_data import normalize_features


class DataPreprocessor:
    """Main data preprocessing class for the ACDS system"""
    
    def __init__(self, config_path: str = "config/params.yaml"):
        """Initialize the preprocessor with configuration"""
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        # Set paths from config
        self.raw_data_path = Path(self.config["paths"]["raw_data"])
        self.processed_data_path = Path(self.config["paths"]["processed_data"])
        self.processed_data_path.mkdir(parents=True, exist_ok=True)
        
        # Initialize encoders and scalers
        self.label_encoder = LabelEncoder()
        self.scaler = StandardScaler()
        
    def load_and_clean(self, train_path: str, test_path: str) -> tuple:
        """Load and clean training and test datasets"""
        # Load data
        train_df = pd.read_csv(train_path)
        test_df = pd.read_csv(test_path)
        
        # Clean data
        train_df = handle_missing_values(train_df)
        train_df = remove_duplicates(train_df)
        test_df = handle_missing_values(test_df)
        test_df = remove_duplicates(test_df)
        
        return train_df, test_df
    
    def encode_categorical(self, df: pd.DataFrame) -> pd.DataFrame:
        """Encode categorical features"""
        df_encoded = df.copy()
        categorical_cols = df_encoded.select_dtypes(include=['object']).columns
        
        for col in categorical_cols:
            df_encoded[col] = self.label_encoder.fit_transform(df_encoded[col].astype(str))
        
        return df_encoded
    
    def preprocess(self, train_path: str, test_path: str, 
                   feature_selection: bool = True, n_features: int = 20) -> dict:
        """
        Full preprocessing pipeline
        
        Args:
            train_path: Path to training data
            test_path: Path to test data
            feature_selection: Whether to perform feature selection
            n_features: Number of features to select
            
        Returns:
            Dictionary containing processed data splits
        """
        # Load and clean data
        train_df, test_df = self.load_and_clean(train_path, test_path)
        
        # Encode categorical features
        train_df = self.encode_categorical(train_df)
        test_df = self.encode_categorical(test_df)
        
        # Separate features and target (assuming last column is target)
        X_train = train_df.iloc[:, :-1]
        y_train = train_df.iloc[:, -1]
        X_test = test_df.iloc[:, :-1]
        y_test = test_df.iloc[:, -1]
        
        # Feature selection if enabled
        if feature_selection and n_features < X_train.shape[1]:
            X_train, X_test = select_features(X_train, y_train, X_test, n_features)
        
        # Normalize features
        X_train = self.scaler.fit_transform(X_train)
        X_test = self.scaler.transform(X_test)
        
        return {
            "X_train": pd.DataFrame(X_train),
            "X_test": pd.DataFrame(X_test),
            "y_train": pd.Series(y_train),
            "y_test": pd.Series(y_test)
        }
    
    def save_processed(self, data: dict, prefix: str = "processed"):
        """Save processed data to files"""
        self.processed_data_path.mkdir(parents=True, exist_ok=True)
        
        data["X_train"].to_csv(self.processed_data_path / f"{prefix}_X_train.csv", index=False)
        data["X_test"].to_csv(self.processed_data_path / f"{prefix}_X_test.csv", index=False)
        data["y_train"].to_csv(self.processed_data_path / f"{prefix}_y_train.csv", index=False)
        data["y_test"].to_csv(self.processed_data_path / f"{prefix}_y_test.csv", index=False)
