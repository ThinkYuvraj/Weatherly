import numpy as np
import torch
import joblib
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from project.database.data_preprocessing import load_data_excel, preprocess_data, create_sequences, split_data
from project.services.model import build_hybrid_model, compile_model, train_model
from sklearn.metrics import mean_squared_error, mean_absolute_error

def calculate_accuracy(y_true, y_pred, tolerance=0.1):
    """
    Calculate prediction accuracy as percentage of predictions within tolerance.
    """
    accuracy = np.mean(np.abs((y_true - y_pred) / y_true) < tolerance) * 100
    return accuracy

def main():
    # Load and preprocess data with 1 lakh (100,000) entries
    df = load_data_excel('project/database/delhi_weather.xlsx', limit=100000)
    data_scaled, scaler = preprocess_data(df)

    # Create sequences
    seq_length = 24  # 24 hours for prediction
    X, y = create_sequences(data_scaled, seq_length)

    # Split data
    X_train, X_val, X_test, y_train, y_val, y_test = split_data(X, y)

    # Build and compile model
    input_shape = (seq_length, data_scaled.shape[1])
    output_dim = data_scaled.shape[1]
    model = build_hybrid_model(input_shape, output_dim)
    model, optimizer, criterion = compile_model(model)

    # Train model (using 50 epochs for faster training)
    model, history = train_model(model, optimizer, criterion, X_train, y_train, X_val, y_val, epochs=50, batch_size=64)

    # Evaluate on test set
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model.to(device)
    model.eval()
    X_test_tensor = torch.tensor(X_test, dtype=torch.float32).to(device)
    with torch.no_grad():
        y_pred = model(X_test_tensor).cpu().numpy()

    # Inverse transform predictions and true values
    y_test_inv = scaler.inverse_transform(y_test)
    y_pred_inv = scaler.inverse_transform(y_pred)

    # Calculate metrics
    rmse = np.sqrt(mean_squared_error(y_test_inv, y_pred_inv))
    mae = mean_absolute_error(y_test_inv, y_pred_inv)
    accuracy = calculate_accuracy(y_test_inv, y_pred_inv)

    print(f"RMSE: {rmse:.4f}")
    print(f"MAE: {mae:.4f}")
    print(f"Accuracy: {accuracy:.2f}%")

    # Save model and scaler
    torch.save(model.state_dict(), 'weather_model.pth')
    joblib.dump(scaler, 'scaler.pkl')
    print("Model saved as weather_model.pth")
    print("Scaler saved as scaler.pkl")

    return model, scaler, history, rmse, mae, accuracy

if __name__ == "__main__":
    main()
