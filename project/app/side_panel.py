import streamlit as st

def render_side_panel():
    """Render the side panel with weather metrics"""
    with st.sidebar:
        # Map placeholder - square container for future map integration
        st.subheader("📍 Location Map")
        st.markdown("""
        <div style="
            width: 100%;
            aspect-ratio: 1;
            background: linear-gradient(135deg, #e3f2fd, #bbdefb);
            border: 2px solid #2196f3;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 20px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        ">
            <div style="text-align: center; color: #1976d2;">
                <div style="font-size: 2em; margin-bottom: 10px;">🗺️</div>
                <div style="font-weight: bold;">Map View</div>
                <div style="font-size: 0.8em; opacity: 0.7;">Coming Soon</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.header("Current Weather")

        # Mock current weather data
        current_temp = 25.3
        current_humidity = 65
        current_wind = 12.5
        current_pressure = 1013.2

        st.metric("Temperature", f"{current_temp}°C")
        st.metric("Humidity", f"{current_humidity}%")
        st.metric("Wind Speed", f"{current_wind} km/h")
        st.metric("Pressure", f"{current_pressure} hPa")

        st.divider()

        st.header("Forecast Summary")
        st.write("Sunny conditions expected for the next 24 hours with temperatures ranging from 22°C to 28°C.")
