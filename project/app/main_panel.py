import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def render_overview_tab(forecast_data):
    """Render the Overview tab with key metrics and summary"""
    st.header("Weather Overview")

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Current Temp", f"{forecast_data['temperature'].iloc[0]:.1f}°C")
    with col2:
        st.metric("Humidity", f"{forecast_data['dewpoint'].iloc[0]:.1f}°C")
    with col3:
        st.metric("Wind Speed", f"{forecast_data['wind_speed'].iloc[0]:.1f} km/h")
    with col4:
        st.metric("Pressure", f"{forecast_data['pressure'].iloc[0]:.1f} hPa")

    # Summary chart
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['temperature'], mode='lines', name='Temperature'))
    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['precipitation'], mode='lines', name='Precipitation'))
    fig.update_layout(title="Temperature and Precipitation Overview", xaxis_title="Time", yaxis_title="Value")
    st.plotly_chart(fig)

def render_hourly_tab(forecast_data):
    """Render the Hourly tab with detailed hourly forecast"""
    st.header("Hourly Forecast")

    # Hourly table
    st.dataframe(forecast_data[['time', 'temperature', 'condition', 'wind_speed', 'precipitation']].head(24))

    # Hourly temperature chart
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['temperature'], mode='lines+markers', name='Temperature'))
    fig.update_layout(title="Hourly Temperature", xaxis_title="Time", yaxis_title="Temperature (°C)")
    st.plotly_chart(fig)

def render_daily_tab(forecast_data):
    """Render the Daily tab with daily aggregates"""
    st.header("Daily Forecast")

    # Group by day
    daily_data = forecast_data.groupby(forecast_data['time'].dt.date).agg({
        'temperature': ['mean', 'min', 'max'],
        'precipitation': 'sum',
        'wind_speed': 'mean',
        'condition': lambda x: x.mode().iloc[0] if not x.mode().empty else 'Unknown'
    }).reset_index()
    daily_data.columns = ['date', 'temp_mean', 'temp_min', 'temp_max', 'precip_sum', 'wind_mean', 'condition']

    today = pd.Timestamp.now().date()
    def highlight_current(row):
        if row['date'] == today:
            return ['background-color: lightblue; color: black'] * len(row)
        else:
            return [''] * len(row)
    styled_df = daily_data.style.apply(highlight_current, axis=1)
    st.dataframe(styled_df)

    # Daily temperature range
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=daily_data['date'], y=daily_data['temp_max'], mode='lines', name='Max Temp', line=dict(color='red')))
    fig.add_trace(go.Scatter(x=daily_data['date'], y=daily_data['temp_min'], mode='lines', name='Min Temp', line=dict(color='blue')))
    fig.update_layout(title="Daily Temperature Range", xaxis_title="Date", yaxis_title="Temperature (°C)")
    st.plotly_chart(fig)

def render_trends_tab(forecast_data):
    """Render the Trends tab with trend analysis"""
    st.header("Weather Trends")

    # Trend charts
    fig = make_subplots(rows=2, cols=2, subplot_titles=("Temperature Trend", "Precipitation Trend", "Wind Speed Trend", "Pressure Trend"))

    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['temperature'], mode='lines'), row=1, col=1)
    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['precipitation'], mode='lines'), row=1, col=2)
    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['wind_speed'], mode='lines'), row=2, col=1)
    fig.add_trace(go.Scatter(x=forecast_data['time'], y=forecast_data['pressure'], mode='lines'), row=2, col=2)

    fig.update_layout(height=600, title_text="Weather Trends")
    st.plotly_chart(fig)

def render_weekly_tab(forecast_data):
    """Render the Weekly tab with weekly aggregates"""
    st.header("Weekly Forecast")

    # Resample to weekly (week ending Monday)
    weekly_data = forecast_data.set_index('time').resample('W-MON').agg({
        'temperature': ['mean', 'min', 'max'],
        'precipitation': 'sum',
        'wind_speed': 'mean',
        'condition': lambda x: x.mode().iloc[0] if not x.mode().empty else 'Unknown'
    }).reset_index()
    weekly_data.columns = ['week_ending', 'temp_mean', 'temp_min', 'temp_max', 'precip_sum', 'wind_mean', 'condition']
    weekly_data['week_ending'] = weekly_data['week_ending'].dt.strftime('%Y-%m-%d')

    st.dataframe(weekly_data)

    # Weekly temperature range chart
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=weekly_data['week_ending'], y=weekly_data['temp_max'], mode='lines+markers', name='Max Temp', line=dict(color='red')))
    fig.add_trace(go.Scatter(x=weekly_data['week_ending'], y=weekly_data['temp_min'], mode='lines+markers', name='Min Temp', line=dict(color='blue')))
    fig.add_trace(go.Scatter(x=weekly_data['week_ending'], y=weekly_data['temp_mean'], mode='lines+markers', name='Avg Temp', line=dict(color='orange')))
    fig.update_layout(title="Weekly Temperature Range", xaxis_title="Week Ending", yaxis_title="Temperature (°C)")
    st.plotly_chart(fig)
