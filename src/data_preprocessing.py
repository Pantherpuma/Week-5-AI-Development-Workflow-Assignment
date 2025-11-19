import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df = df.drop_duplicates()
    df = df.fillna(df.mean(numeric_only=True))
    return df

def encode_and_scale(df):
    numerical = df.select_dtypes(include='number')
    scaler = StandardScaler()
    df[numerical.columns] = scaler.fit_transform(numerical)
    return df
