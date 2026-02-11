import numpy as np
import torch
from ..database.data_preprocessing import load_data, preprocess_data, create_sequences, split_data
from ..services.model import build_hybrid_model, compile_model, train_model
from sklearn.metrics import mean_squared_error, mean_absolute_error

def calculate_accuracy(y_true, y_pred, tolerance=0.1):
    """
    Calculate prediction accuracy as percentage of predictions within tolerance.
    """
    accuracy = np.mean(np.abs((y_true - y_pred) / y_true) < tolerance) * 100
    return accuracy

def main():
    # Load and preprocess data
    df = load_data('database/delhi_weather_data.csv')  # Assume CSV file exists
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

    # Train model
    model, history = train_model(model, X_train, y_train, X_val, y_val)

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

    # Save model
    torch.save(model.state_dict(), 'weather_model.pth')
    print("Model saved as weather_model.pth")

    return model, scaler, history, rmse, mae, accuracy

if __name__ == "__main__":
    main()
