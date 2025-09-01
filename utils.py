import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_data(path: str) -> pd.DataFrame:
    """Load dataset from CSV file."""
    return pd.read_csv(path)

def preprocess_data(df: pd.DataFrame):
    """Encode categorical columns and return features, target."""
    label_encoders = {}
    for col in df.select_dtypes(include=['object']).columns:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        label_encoders[col] = le
    
    X = df.drop("fraud_reported", axis=1)
    y = df["fraud_reported"]
    return X, y, label_encoders
