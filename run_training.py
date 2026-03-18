import sys
sys.path.insert(0, '.')
from project.services.train import main
import json

# Run training
model, scaler, history, rmse, mae, accuracy = main()

# Save metrics
metrics = {
    'rmse': float(rmse),
    'mae': float(mae),
    'accuracy': float(accuracy),
    'epochs': len(history['train_loss'])
}
with open('metrics.json', 'w') as f:
    json.dump(metrics, f, indent=2)

print('=== FINAL METRICS ===')
print(f'RMSE: {rmse:.4f}')
print(f'MAE: {mae:.4f}')
print(f'Accuracy: {accuracy:.2f}%')
print(f'Epochs: {len(history["train_loss"])}')
print('Metrics saved to metrics.json')

