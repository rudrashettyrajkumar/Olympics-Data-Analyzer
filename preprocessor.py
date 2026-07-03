"""
Preprocessor for Olympics Data Analyzer.
Handles data loading, merging, and feature engineering.
"""

import pandas as pd
import numpy as np


def preprocess(df, regions):
    """
    Preprocess the Olympic athlete events data.
    
    Args:
        df: DataFrame from athlete_events.csv
        regions: DataFrame from noc_regions.csv
        
    Returns:
        Preprocessed DataFrame with medal dummy columns
    """
    # Filter for Summer Olympics only
    df = df[df['Season'] == 'Summer']
    
    # Merge with regions data
    df = df.merge(regions, on='NOC', how='left')
    
    # Remove duplicates
    df.drop_duplicates(inplace=True)
    
    # Create one-hot encoded medal columns (explicitly use int dtype)
    medal_dummies = pd.get_dummies(df['Medal'], dtype=int)
    df = pd.concat([df, medal_dummies], axis=1)
    
    return df
