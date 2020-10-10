"""
Utility functions for normalizing campaign names and cleaning data.
Used across Google, Facebook, and CRM data sources.
"""

import re
import pandas as pd

def normalize_campaign(name: str) -> str:
    """Lowercase, strip, remove country codes."""
    name = name.strip().lower()
    name = re.sub(r"(uk|ua|ru|pl)\s+", "", name)
    return name.title()

def normalize_currency(df: pd.DataFrame, col: str = "currency") -> pd.DataFrame:
    """Force uppercase currency symbols."""
    if col in df.columns:
        df[col] = df[col].str.upper()
    return df
