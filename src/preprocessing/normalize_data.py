"""
Data Normalization Module for ACDS
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
from pathlib import Path
import joblib


class DataNormalizer:
    """Data normalization class with multiple scaling methods"""
    
    def __init__(self, method: str = "standard", save_scaler: bool = True):
        """
        Initialize the normalizer
        
        Args:
            method: Normalization method ('standard', 'minmax', 'robust')
            save_scaler: Whether to save the fitted scaler
        """
        self.method = method
        self.save_scaler = save_scaler
        self.scaler = None
        self._initialize_scaler()
    
    def _initialize_scaler(self):
        """Initialize the scaler based on method"""
        if self.method == "standard":
            self.scaler = StandardScaler()
        elif self.method == "minmax":
            self.scaler = MinMaxScaler()
        elif self.method == "robust":
            self.scaler = RobustScaler()
        else:
            raise ValueError(f"Unknown normalization method: {self.method}")
    
    def fit_transform(self, df: pd.DataFrame, columns: list = None) -> pd.DataFrame:
        """
        Fit the scaler on the data and transform it
        
        Args:
            df: Input DataFrame
            columns: Specific columns to normalize (if None, normalize all numerical)
        
        Returns:
            Normalized DataFrame
        """
        df_normalized = df.copy()
        
        if columns is None:
            columns = df.select_dtypes(include=[np.number]).columns.tolist()
        
        df_normalized[columns] = self.scaler.fit_transform(df[columns])
        
        if self.save_scaler:
            self.save_scaler_to_file()
        
        return df_normalized
    
    def transform(self, df: pd.DataFrame, columns: list = None) -> pd.DataFrame:
        """
        Transform data using already fitted scaler
        
        Args:
            df: Input DataFrame
            columns: Specific columns to normalize (if None, normalize all numerical)
        
        Returns:
            Normalized DataFrame
        """
        if self.scaler is None:
            raise ValueError("Scaler has not been fitted. Call fit_transform first.")
        
        df_normalized = df.copy()
        
        if columns is None:
            columns = df.select_dtypes(include=[np.number]).columns.tolist()
        
        df_normalized[columns] = self.scaler.transform(df[columns])
        
        return df_normalized
    
    def save_scaler_to_file(self, path: str = "models/scaler.pkl"):
        """Save the fitted scaler to file"""
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.scaler, path)
    
    def load_scaler_from_file(self, path: str = "models/scaler.pkl"):
        """Load a fitted scaler from file"""
        self.scaler = joblib.load(path)


def normalize_features(df: pd.DataFrame, method: str = "standard", 
                      columns: list = None) -> pd.DataFrame:
    """
    Simple function to normalize features
    
    Args:
        df: Input DataFrame
        method: Normalization method ('standard', 'minmax', 'robust')
        columns: Specific columns to normalize
    
    Returns:
        Normalized DataFrame
    """
    normalizer = DataNormalizer(method=method, save_scaler=False)
    return normalizer.fit_transform(df, columns)
