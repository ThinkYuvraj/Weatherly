import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split

def load_data(file_path):
    """
    Load the Delhi weather dataset from CSV.
    """
    df = pd.read_csv(file_path)
    df['time'] = pd.to_datetime(df['time'])
    df = df.set_index('time')
    return df

def preprocess_data(df):
    """
    Preprocess the data: handle missing values, normalize, create sliding windows.
    """
    # Handle missing values
    df = df.fillna(method='ffill').fillna(method='bfill')

    # Select features
    features = ['2m_temperature', '2m_dewpoint_temperature', 'surface_pressure',
                'total_precipitation', 'shortwave_radiation', 'longwave_radiation',
                'skin_temperature', '10m_u_component_of_wind', '10m_v_component_of_wind']

    data = df[features].values

    # Normalize data
    scaler = MinMaxScaler()
    data_scaled = scaler.fit_transform(data)

    return data_scaled, scaler

def create_sequences(data, seq_length):
    """
    Create sequences for supervised learning.
    """
    X, y = [], []
    for i in range(len(data) - seq_length):
        X.append(data[i:i+seq_length])
        y.append(data[i+seq_length])
    return np.array(X), np.array(y)

def split_data(X, y, test_size=0.2, val_size=0.1):
    """
    Split data into train, validation, and test sets.
    """
    X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=test_size+val_size, shuffle=False)
    X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=test_size/(test_size+val_size), shuffle=False)
    return X_train, X_val, X_test, y_train, y_val, y_test
