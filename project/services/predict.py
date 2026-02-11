import numpy as np
import pandas as pd
import torch
from .model import HybridModel
from sklearn.preprocessing import MinMaxScaler
import joblib
import os

def forecast_weather(steps=24, model_path='weather_model.pth', scaler_path='scaler.pkl'):
    """
    Forecast weather parameters using the trained model.

    Args:
        steps (int): Number of steps to forecast (default 24 for 24 hours)
        model_path (str): Path to the saved model
        scaler_path (str): Path to the saved scaler

    Returns:
        pd.DataFrame: Forecasted weather data
    """
    try:
        # Load the trained model
        if not os.path.exists(model_path):
            print(f"Model file {model_path} not found. Using mock data.")
            return get_mock_forecast(steps)

        # Assume input_size is 8 (features), adjust if needed
        input_size = 8
        model = HybridModel(input_size=input_size, output_dim=input_size)
        model.load_state_dict(torch.load(model_path))
        model.eval()

        # Load the scaler
        if not os.path.exists(scaler_path):
            print(f"Scaler file {scaler_path} not found. Using mock data.")
            return get_mock_forecast(steps)

        scaler = joblib.load(scaler_path)

        # Load recent data for prediction (assuming we have some recent data)
        # For now, we'll use mock data as seed
        recent_data = get_mock_recent_data()

        # Preprocess the data
        scaled_data = scaler.transform(recent_data)

        # Make predictions
        predictions = []
        current_input = scaled_data[-24:].copy()  # Use last 24 hours as sequence

        for _ in range(steps):
            # Predict next step
            with torch.no_grad():
                input_tensor = torch.tensor(current_input.reshape(1, 24, -1), dtype=torch.float32)
                pred = model(input_tensor).cpu().numpy()
            predictions.append(pred[0])

            # Update input for next prediction (shift and add new prediction)
            current_input = np.roll(current_input, -1, axis=0)
            current_input[-1] = pred[0]

        # Inverse transform predictions
        predictions = np.array(predictions)
        predictions_inv = scaler.inverse_transform(predictions)

        # Create forecast DataFrame
        forecast_times = pd.date_range(start=pd.Timestamp.now(), periods=steps, freq='H')
        forecast_df = pd.DataFrame(predictions_inv,
                                   columns=['temperature', 'dewpoint', 'pressure', 'precipitation', 'radiation', 'skin_temp', 'wind_u', 'wind_v'],
                                   index=forecast_times)

        # Add derived columns
        forecast_df['wind_speed'] = np.sqrt(forecast_df['wind_u']**2 + forecast_df['wind_v']**2)
        forecast_df['condition'] = get_weather_condition(forecast_df)

        return forecast_df.reset_index().rename(columns={'index': 'time'})

    except Exception as e:
        print(f"Error in forecasting: {e}")
        return get_mock_forecast(steps)

def get_mock_recent_data():
    """
    Generate mock recent data for seeding predictions.
    """
    # Generate some historical data
    np.random.seed(42)
    data = []
    for i in range(24):  # 24 hours of recent data
        row = [
            25 + np.random.normal(0, 5),  # temperature
            20 + np.random.normal(0, 3),  # dewpoint
            1013 + np.random.normal(0, 10),  # pressure
            max(0, np.random.exponential(0.1)),  # precipitation
            200 + np.random.normal(0, 50),  # radiation
            24 + np.random.normal(0, 4),  # skin_temp
            np.random.normal(0, 5),  # wind_u
            np.random.normal(0, 5),  # wind_v
        ]
        data.append(row)
    return np.array(data)

def get_mock_forecast(steps=24):
    """
    Generate mock forecast data when model is not available.
    """
    times = pd.date_range(start=pd.Timestamp.now(), periods=steps, freq='H')
    forecast = pd.DataFrame({
        'time': times,
        'temperature': np.random.normal(25, 5, steps),
        'dewpoint': np.random.normal(20, 3, steps),
        'pressure': np.random.normal(1013, 10, steps),
        'precipitation': np.random.exponential(0.1, steps),
        'radiation': np.random.normal(250, 50, steps),
        'skin_temp': np.random.normal(24, 4, steps),
        'wind_u': np.random.normal(0, 5, steps),
        'wind_v': np.random.normal(0, 5, steps),
    })

    # Add derived columns
    forecast['wind_speed'] = np.sqrt(forecast['wind_u']**2 + forecast['wind_v']**2)
    forecast['condition'] = get_weather_condition(forecast)

    return forecast

def get_weather_condition(df):
    """
    Determine weather condition based on temperature and precipitation.
    """
    conditions = []
    for _, row in df.iterrows():
        if row['precipitation'] > 1.0:
            conditions.append('Rainy')
        elif row['temperature'] > 30:
            conditions.append('Sunny')
        elif row['temperature'] < 15:
            conditions.append('Cold')
        else:
            conditions.append('Cloudy')
    return conditions
