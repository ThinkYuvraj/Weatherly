# Weather Forecasting App

A weather forecasting application with a Streamlit interface and organized services.

## Project Structure

```
.
├── .gitignore
├── header.py               # Header component
├── main_panel.py           # Main panel component
├── python312.exe
├── miniconda.exe
├── README.md               # This file
├── requirements.txt        # Python dependencies
├── side_panel.py           # Side panel component
└── project/
    ├── TODO.md             # Project tasks
    ├── api/
    │   ├── model_insights.py # Model insights component
    │   └── train.py        # Training script
    ├── app/
    │   ├── __init__.py
    │   └── app.py          # Main Streamlit application
    ├── database/
    │   ├── convert_excel_to_csv.py # Data conversion utility
    │   ├── data_preprocessing.py   # Data processing utilities
    │   ├── delhi_weather_data.csv  # Weather data
    │   └── delhi_weather.xlsx      # Raw weather data
    └── services/
        ├── model.py        # Machine learning model
        ├── predict.py      # Prediction script
        └── train.py        # Model training script
```

## Setup and Installation

### Streamlit App

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run project/app/app.py
   ```

## Features

- Weather forecasting with machine learning models
- Interactive dashboard with multiple views (Overview, Hourly, Daily, Trends)
- Model insights and performance metrics
- Responsive design with dark theme

## Testing

To run the model tests:

```bash
python -m project.tests.test_model
```

This will test the hybrid LSTM-GRU model building, compilation, forward pass, and training.

## Usage

1. Start the Streamlit app as described in Setup.
2. Open the provided local URL in your browser (e.g., http://localhost:8501).
3. Use the search bar at the top to search for a city.
4. Navigate through the tabs (Overview, Hourly, Daily, Trends, Model Insights) using the buttons below the header.
5. View weather data, forecasts, and model performance metrics.

## Technologies Used

- **Interface**: Python, Streamlit, Pandas, NumPy, Plotly
- **Models**: Scikit-learn, PyTorch
- Deployment Phase Started shifting the Raw data to  MongoDB. 
