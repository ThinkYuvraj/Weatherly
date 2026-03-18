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
                <div style="font-size: 0.8em; opacity: 0.7;">Coming Soon!</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        # Weather Objective and Summary
        st.subheader("🎯 Model Objective")
        st.header("Problem Statement (Al Bot Integration)")
        st.write("Any weather forecasting systems provide numerical predictions and dashboards, but users often struggle to interpret this data and translate it into practical decisions.Farmers, travelers, and general users may not understand complex weather metrics such as humidity, pressure, wind speed, or precipitation probability. Existing weather applications also lack interactive assistance that allows users to ask natural language questions about future weather conditions.") 
        st.header("Solution Overview")
        st.write("Therefore, there is a need for an Al-powered conversational assistant integrated with a weather forecasting system that can interpret model predictions and provide intelligent, human-like responses to user queries. This system will allow users to interact with the weather model through natural language and receive personalized insights, alerts, and recommendations based on predicted weather conditions. By bridging the gap between complex weather data and user understanding, this project aims to enhance the usability and impact of weather forecasts for a wide range of users.")