import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import numpy as np

class HybridModel(nn.Module):
    def __init__(self, input_size, hidden_size_lstm1=128, hidden_size_lstm2=64, hidden_size_gru1=64, hidden_size_gru2=32, output_dim=1, dropout=0.2):
        super(HybridModel, self).__init__()
        self.lstm1 = nn.LSTM(input_size, hidden_size_lstm1, batch_first=True)
        self.dropout1 = nn.Dropout(dropout)
        self.lstm2 = nn.LSTM(hidden_size_lstm1, hidden_size_lstm2, batch_first=True)
        self.dropout2 = nn.Dropout(dropout)
        self.gru1 = nn.GRU(hidden_size_lstm2, hidden_size_gru1, batch_first=True)
        self.dropout3 = nn.Dropout(dropout)
        self.gru2 = nn.GRU(hidden_size_gru1, hidden_size_gru2, batch_first=True)
        self.dropout4 = nn.Dropout(dropout)
        self.fc = nn.Linear(hidden_size_gru2, output_dim)

    def forward(self, x):
        out, _ = self.lstm1(x)
        out = self.dropout1(out)
        out, _ = self.lstm2(out)
        out = self.dropout2(out)
        out, _ = self.gru1(out)
        out = self.dropout3(out)
        out, _ = self.gru2(out)
        out = self.dropout4(out)
        out = out[:, -1, :]  # Take the last time step 
        out = self.fc(out)
        return out

def build_hybrid_model(input_shape, output_dim):
    """
    Build a hybrid LSTM-GRU model for weather forecasting.
    """
    input_size = input_shape[-1]  # features
    model = HybridModel(input_size=input_size, output_dim=output_dim)
    return model

def compile_model(model):
    """
    Compile the model with Adam optimizer and MSE loss.
    """
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    criterion = nn.MSELoss()
    return model, optimizer, criterion

def train_model(model, optimizer, criterion, X_train, y_train, X_val, y_val, epochs=200, batch_size=32, patience=10):
    """
    Train the model with early stopping.
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model.to(device)

    # Convert to tensors
    X_train = torch.tensor(X_train, dtype=torch.float32).to(device)
    y_train = torch.tensor(y_train, dtype=torch.float32).to(device)
    X_val = torch.tensor(X_val, dtype=torch.float32).to(device)
    y_val = torch.tensor(y_val, dtype=torch.float32).to(device)

    train_dataset = TensorDataset(X_train, y_train)
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)

    best_val_loss = float('inf')
    patience_counter = 0
    best_model_state = None

    history = {'train_loss': [], 'val_loss': []}

    for epoch in range(epochs):
        model.train()
        train_loss = 0.0
        for X_batch, y_batch in train_loader:
            optimizer.zero_grad()
            outputs = model(X_batch)
            loss = criterion(outputs, y_batch)
            loss.backward()
            optimizer.step()
            train_loss += loss.item() * X_batch.size(0)

        if len(X_train) > 0:
            train_loss /= len(X_train)
        else:
            train_loss = 0.0
        history['train_loss'].append(train_loss)

        # Validation
        model.eval()
        with torch.no_grad():
            val_outputs = model(X_val)
            val_loss = criterion(val_outputs, y_val).item()
        history['val_loss'].append(val_loss)

        print(f'Epoch {epoch+1}/{epochs}, Train Loss: {train_loss:.4f}, Val Loss: {val_loss:.4f}')

        # Early stopping
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            patience_counter = 0  
            best_model_state = model.state_dict()
        else:
            patience_counter += 1
            if patience_counter >= patience:
                print(f'Early stopping at epoch {epoch+1}')
                break

    # Restore best weights
    if best_model_state:
        model.load_state_dict(best_model_state)

    return model, history