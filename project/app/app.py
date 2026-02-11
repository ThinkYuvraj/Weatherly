import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import random
from header import render_header
from side_panel import render_side_panel
from main_panel import render_overview_tab, render_hourly_tab, render_daily_tab, render_trends_tab
from model_insights import render_model_insights
st.set_page_config(page_title="Weatherly", page_icon="🌤️", layout="wide")

#  cd project/app && streamlit run app.py --server.port 8502

# Custom CSS for dark theme and animations
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        animation: gradientShift 15s ease infinite;
    }
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3);
        position: relative;
        overflow: hidden;
    }
    .stButton>button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: left 0.5s;
    }
    .stButton>button:hover::before {
        left: 100%;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: translateY(-2px) scale(1.05);
        box-shadow: 0 8px 25px rgba(76, 175, 80, 0.4);
    }
    .card {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        animation: fadeInUp 0.8s ease-out;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
    }
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .metric-card {
        text-align: center;
        color: white;
        animation: pulse 2s infinite;
    }
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    .rainy-bg {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        animation: rain 0.5s linear infinite, thunder 3s infinite;
    }
    @keyframes rain {
        0% { background-position: 0% 0%; }
        100% { background-position: 100% 100%; }
    }
    @keyframes thunder {
        0%, 97% { opacity: 1; }
        98%, 100% { opacity: 0.3; }
    }
    .stHeader {
        animation: slideInLeft 1s ease-out;
    }
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    .stDataFrame {
        animation: fadeIn 1.2s ease-out;
        border-radius: 10px;
        overflow: hidden;
    }
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    .plotly-graph-div {
        animation: zoomIn 1s ease-out;
        border-radius: 15px;
        overflow: hidden;
    }
    @keyframes zoomIn {
        from {
            opacity: 0;
            transform: scale(0.9);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    /* Sliding animations for tab content */
    .tab-content {
        animation: slideInRight 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    .tab-content.overview {
        animation: slideInLeft 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    .tab-content.hourly {
        animation: slideInUp 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .tab-content.daily {
        animation: slideInDown 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes slideInDown {
        from {
            opacity: 0;
            transform: translateY(-50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    .tab-content.trends {
        animation: zoomInFade 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes zoomInFade {
        from {
            opacity: 0;
            transform: scale(0.8);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    .tab-content.model-insights {
        animation: rotateIn 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }
    @keyframes rotateIn {
        from {
            opacity: 0;
            transform: rotate(-10deg) scale(0.9);
        }
        to {
            opacity: 1;
            transform: rotate(0deg) scale(1);
        }
    }
</style>
""", unsafe_allow_html=True)

# Mock data for demonstration
@st.cache_data
def get_mock_forecast():
    
    now = pd.Timestamp.now()
    start_time = now.replace(minute=0, second=0, microsecond=0)
    times = pd.date_range(start=start_time, periods=24, freq='h')
    forecast = pd.DataFrame({
        'time': times,
        'temperature': np.random.normal(25, 5, 24),
        'dewpoint': np.random.normal(20, 3, 24),
        'precipitation': np.random.exponential(0.1, 24),
        'wind_speed': np.random.normal(10, 3, 24),
        'pressure': np.random.normal(1013, 10, 24),
        'condition': np.random.choice(['Sunny', 'Cloudy', 'Rainy', 'Windy'], 24)
    })
    return forecast
@st.cache_data
def get_mock_metrics():
    return {
        'rmse': 1.23,
        'mae': 0.89,
        'accuracy': 94.5,
        'epochs': 150
    }

def main():
    # Render header
    selected_tab = render_header()

    # Render side panel
    render_side_panel()

    # Get data
    forecast_data = get_mock_forecast()
    metrics = get_mock_metrics()

    # Main content based on selected tab
    if selected_tab == "Overview":
        st.markdown('<div class="tab-content overview">', unsafe_allow_html=True)
        render_overview_tab(forecast_data)
        st.markdown('</div>', unsafe_allow_html=True)

    elif selected_tab == "Hourly":
        st.markdown('<div class="tab-content hourly">', unsafe_allow_html=True)
        render_hourly_tab(forecast_data)
        st.markdown('</div>', unsafe_allow_html=True)

    elif selected_tab == "Daily":
        st.markdown('<div class="tab-content daily">', unsafe_allow_html=True)
        render_daily_tab(forecast_data)
        st.markdown('</div>', unsafe_allow_html=True)

    elif selected_tab == "Trends":
        st.markdown('<div class="tab-content trends">', unsafe_allow_html=True)
        render_trends_tab(forecast_data)
        st.markdown('</div>', unsafe_allow_html=True)

    elif selected_tab == "Model Insights":
        st.markdown('<div class="tab-content model-insights">', unsafe_allow_html=True)
        render_model_insights(metrics)
        st.markdown('</div>', unsafe_allow_html=True)

    # Dynamic background based on weather
    current_condition = forecast_data['condition'].iloc[0]
    if current_condition == 'Rainy':
        st.markdown('<div class="rainy-bg" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1;"></div>', unsafe_allow_html=True)
        
if __name__ == "__main__":
    main()