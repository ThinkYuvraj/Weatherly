# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import numpy as np
import textwrap
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import random
from header import render_header
from side_panel import render_side_panel
from main_panel import render_overview_tab, render_hourly_tab, render_daily_tab, render_trends_tab, render_weekly_tab
from model_insights import render_model_insights
from chatbot import render_chatbot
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

    .tab-content, .tab-content.overview, .tab-content.hourly, .tab-content.daily, .tab-content.trends, .tab-content.model-insights, .tab-content.weekly {
        animation: fadeTransition 0.002s ease-in-out;
    }
    @keyframes fadeTransition {
        from { opacity: 0.3; }
        to { opacity: 1; }
    }
    .chat-panel::-webkit-scrollbar {
        width: 6px !important;
    }
    .chat-panel::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.1) !important;
    }
    .chat-panel::-webkit-scrollbar-thumb {
        background: rgba(255,255,255,0.3) !important;
        border-radius: 3px !important;
    }
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(100%) scale(0.95);
        }
        to {
            opacity: 1;
            transform: translateX(0) scale(1);
        }
    }
    .chat-close {
        position: absolute !important;
        top: 15px !important;
        right: 20px !important;
        background: none !important;
        border: none !important;
        font-size: 24px !important;
        cursor: pointer !important;
        color: rgba(255,255,255,0.8) !important;
    }


# Right Chat Panel Glassmorphism for AI assistant
    .glass-window {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(30px);
        -webkit-backdrop-filter: blur(30px);
        border-radius: 28px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        box-shadow: 0 32px 64px rgba(0, 0, 0, 0.35);
        overflow: hidden;
        height: 90vh;
        margin: 5px 0;
        padding: 0;
        position: relative;
    }
    .chat-right-panel {
        height: 100%;
        display: flex;
        flex-direction: column;
        background: transparent;
        border: none;
        box-shadow: none;
        padding: 0;
        margin: 0;
    }
    .panel-header {
        background: rgba(255, 255, 255, 0.12);
        padding: 20px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.15);
        text-align: center;
    }
    .panel-header h2 {
        margin: 0;
        color: white;
        font-size: 1.3em;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }
    .panel-toggle {
        padding: 15px 20px;
        background: rgba(255, 255, 255, 0.06);
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }
    .glass-btn {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 20px;
        padding: 8px 16px;
        color: white;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    .glass-btn:hover {
        background: rgba(255, 255, 255, 0.3);
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    .chat-area {
        flex: 1;
        padding: 20px;
        overflow-y: auto;
        background: rgba(255, 255, 255, 0.03);
    }
    .panel-footer {
        padding: 12px 20px;
        background: rgba(255, 255, 255, 0.08);
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
        font-size: 0.85em;
        color: rgba(255, 255, 255, 0.7);
    }
    .chat-right-panel .stChatMessage {
        background: rgba(255, 255, 255, 0.12) !important;
        backdrop-filter: blur(12px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.25);
        margin-bottom: 12px;
        padding: 12px 16px;
    }
    .chat-right-panel .stChatMessage.user {
        background: rgba(76, 175, 80, 0.25) !important;
        margin-left: auto;
    }
    .chat-right-panel .stChatMessage.assistant {
        background: rgba(255, 255, 255, 0.08) !important;
    }
    .chat-right-panel .stChatInput {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 22px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 8px;
        margin-top: auto;
    }
    .chat-right-panel .stChatInput input {
        background: transparent;
        border: none;
        color: white;
        font-size: 14px;
    }
    .chat-right-panel h1 {
        color: white !important;
        font-size: 1.4em;
        margin-bottom: 15px;
        text-align: center;
    }
    .chat-right-panel .stChatMessage {
        background: rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px);
        border-radius: 18px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        margin-bottom: 8px;
    }
    .chat-right-panel .stChatMessage.user {
        background: rgba(76, 175, 80, 0.3) !important;
    }
    .chat-right-panel .stChatMessage.assistant {
        background: rgba(255, 255, 255, 0.05) !important;
    }
    .chat-right-panel .stChatInput input {
        background: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 20px;
        color: white;
        backdrop-filter: blur(10px);
    }
    .chat-right-panel .stChatInput input::placeholder {
        color: rgba(255, 255, 255, 0.6);
    }
    .chat-right-panel::-webkit-scrollbar {
        width: 4px;
    }
    .chat-right-panel::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.3);
        border-radius: 2px;
    }
    @keyframes fadeInOverlay {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    .glass-modal {
        width: 90%;
        max-width: 800px;
        height: 80vh;
        max-height: 700px;
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(25px);
        border-radius: 24px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 25px 45px rgba(0, 0, 0, 0.3);
        overflow: hidden;
        animation: slideUpModal 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
    }
    @keyframes slideUpModal {
        from {
            opacity: 0;
            transform: translateY(50px) scale(0.95);
        }
        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }
    .modal-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 20px 24px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        background: rgba(255, 255, 255, 0.05);
    }
    .modal-header h2 {
        margin: 0;
        color: white;
        font-size: 1.5em;
    }
    
    .modal-content {
        height: calc(100% - 120px);
        padding: 24px;
        overflow-y: auto;
        scrollbar-width: thin;
    }
    .modal-content::-webkit-scrollbar {
        width: 6px;
    }
    .modal-content::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.1);
    }
    .modal-content::-webkit-scrollbar-thumb {
        background: rgba(255,255,255,0.3);
        border-radius: 3px;
    }
    .modal-footer {
        padding: 16px 24px;
        text-align: center;
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        background: rgba(255, 255, 255, 0.05);
        color: rgba(255, 255, 255, 0.7);
    }
""", unsafe_allow_html=True)
# Mock data for demonstration
@st.cache_data
def get_mock_forecast():
    
    now = pd.Timestamp.now()
    start_time = now.replace(minute=0, second=0, microsecond=0) - pd.Timedelta(hours=168)
    times = pd.date_range(start=start_time, periods=336, freq='h')  # 15 days (7 past + 7 future + today)
    forecast = pd.DataFrame({
        'time': times,
        'temperature': np.random.normal(25, 5, 336),
        'dewpoint': np.random.normal(20, 3, 336),
        'precipitation': np.random.exponential(0.1, 336),
        'wind_speed': np.random.normal(10, 3, 336),
        'pressure': np.random.normal(1013, 10, 336),
        'condition': np.random.choice(['Sunny', 'Cloudy', 'Rainy', 'Windy'], 336)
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
    if 'chat_open' not in st.session_state:
        st.session_state.chat_open = False

    # Render header
    selected_tab = render_header()

    # Render side panel (left sidebar)
    render_side_panel()

    # Get data
    forecast_data = get_mock_forecast()
    metrics = get_mock_metrics()

    # Layout columns for main and chat: main left, chat right
    col_main, col_chat = st.columns([3, 1])

   # Right chat glass panel with new CSS structure.
    with col_chat: 
        if st.session_state.chat_open:
            st.markdown('<div class="glass-window">', unsafe_allow_html=True)

            st.markdown('<div class="chat-right-panel">', unsafe_allow_html=True)
            st.markdown('''
            <div class="panel-header">
                <h2>Weatherly Assistant</h2>
                <button class="chat-close" onclick="parent.streamlit_set_component_value({chat_open: false}); window.parent.streamlit.rerun();" style="font-size: 24px;">✕</button>
            </div>
            ''', unsafe_allow_html=True)
            st.markdown('<div class="chat-area">', unsafe_allow_html=True)
            render_chatbot(forecast_data)
            st.markdown('</div></div>', unsafe_allow_html=True)
    # Main content based on selected tab:
    with col_main:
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

            elif selected_tab == "Weekly":
                st.markdown('<div class="tab-content weekly">', unsafe_allow_html=True)
                render_weekly_tab(forecast_data)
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

