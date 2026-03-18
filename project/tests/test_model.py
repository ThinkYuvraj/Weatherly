import torch
import numpy as np
from ..services.model import build_hybrid_model, compile_model, train_model

def test_model():
    print("Testing Hybrid LSTM-GRU Model...")

    # Test model building
    input_shape = (None, 10, 5)  # batch, seq_len, features
    output_dim = 1
    model = build_hybrid_model(input_shape, output_dim)
    print("✓ Model built successfully")

    # Test compilation
    model, optimizer, criterion = compile_model(model)
    print("✓ Model compiled successfully")

    # Test forward pass
    dummy_input = torch.randn(32, 10, 5)  # batch_size, seq_len, features
    output = model(dummy_input)
    print(f"✓ Forward pass successful, output shape: {output.shape}")

    # Test training with small dummy data
    X_train = np.random.randn(100, 10, 5)
    y_train = np.random.randn(100, 1)
    X_val = np.random.randn(20, 10, 5)
    y_val = np.random.randn(20, 1)

    trained_model, history = train_model(model, optimizer, criterion, X_train, y_train, X_val, y_val, epochs=5, batch_size=16)
    print("✓ Training completed successfully")
    print(f"  Final train loss: {history['train_loss'][-1]:.4f}")
    print(f"  Final val loss: {history['val_loss'][-1]:.4f}")

    print("All tests passed!")

if __name__ == "__main__":
    test_model()
