"""
Feature Selection Module for ACDS
"""

import pandas as pd
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif, mutual_info_classif
from sklearn.ensemble import RandomForestClassifier
import warnings
warnings.filterwarnings('ignore')


def select_features(X_train: pd.DataFrame, y_train: pd.Series, 
                   X_test: pd.DataFrame, n_features: int = 20, 
                   method: str = "mutual_info") -> tuple:
    """
    Select the most important features using various methods
    
    Args:
        X_train: Training features
        y_train: Training labels
        X_test: Test features
        n_features: Number of features to select
        method: Feature selection method ('mutual_info', 'f_classif', 'random_forest')
    
    Returns:
        Tuple of (X_train_selected, X_test_selected)
    """
    if n_features >= X_train.shape[1]:
        return X_train, X_test
    
    if method == "mutual_info":
        selector = SelectKBest(mutual_info_classif, k=n_features)
    elif method == "f_classif":
        selector = SelectKBest(f_classif, k=n_features)
    elif method == "random_forest":
        # Use Random Forest feature importance
        rf = RandomForestClassifier(n_estimators=100, random_state=42)
        rf.fit(X_train, y_train)
        
        # Get feature importances
        importances = pd.Series(rf.feature_importances_, index=X_train.columns)
        
        # Select top n features
        top_features = importances.nlargest(n_features).index
        return X_train[top_features], X_test[top_features]
    else:
        raise ValueError(f"Unknown feature selection method: {method}")
    
    # Fit and transform
    X_train_selected = selector.fit_transform(X_train, y_train)
    X_test_selected = selector.transform(X_test)
    
    # Get selected feature names
    selected_features = X_train.columns[selector.get_support()]
    
    # Convert back to DataFrame with proper column names
    X_train_selected = pd.DataFrame(X_train_selected, columns=selected_features, index=X_train.index)
    X_test_selected = pd.DataFrame(X_test_selected, columns=selected_features, index=X_test.index)
    
    return X_train_selected, X_test_selected


def get_feature_importance(X_train: pd.DataFrame, y_train: pd.Series, 
                          method: str = "random_forest") -> pd.Series:
    """
    Get feature importance scores
    
    Args:
        X_train: Training features
        y_train: Training labels
        method: Method to calculate importance ('random_forest', 'mutual_info', 'f_classif')
    
    Returns:
        Series of feature importance scores
    """
    if method == "random_forest":
        rf = RandomForestClassifier(n_estimators=100, random_state=42)
        rf.fit(X_train, y_train)
        importances = pd.Series(rf.feature_importances_, index=X_train.columns)
    
    elif method == "mutual_info":
        from sklearn.feature_selection import mutual_info_classif
        mi_scores = mutual_info_classif(X_train, y_train)
        importances = pd.Series(mi_scores, index=X_train.columns)
    
    elif method == "f_classif":
        from sklearn.feature_selection import f_classif
        f_scores, _ = f_classif(X_train, y_train)
        importances = pd.Series(f_scores, index=X_train.columns)
    
    else:
        raise ValueError(f"Unknown method: {method}")
    
    return importances.sort_values(ascending=False)
