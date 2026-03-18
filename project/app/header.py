import streamlit as st
# from chatbot_fixed import render_chatbot  # moved to app.py

def render_header():
    st.markdown("""
    <div style="text-align: center; padding: 20px;">
        <h1 style="color: white; font-size: 3em; margin-bottom: 10px;">🌤️ Weatherly</h1>
        <p style="color: rgba(255,255,255,0.8); font-size: 1.2em;">Advanced Weather Forecasting Dashboard</p>
    </div>
    """, unsafe_allow_html=True)
    # Search bar
    st.markdown("""
    <style>
        .search-bar {
            display: flex;
            justify-content: center;
            margin: 20px 0;
        }
        .search-input {
            width: 50%;
            padding: 10px 15px;
            border: 2px solid rgba(76, 175, 80, 0.3);
            border-radius: 25px;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            color: rgba(255, 255, 255, 0.9);
            font-size: 16px;
            outline: none;
            transition: all 0.3s ease;
        }
        .search-input:focus {
            border-color: rgba(76, 175, 80, 0.8);
            background: rgba(255, 255, 255, 0.15);
            box-shadow: 0 0 10px rgba(76, 175, 80, 0.3);
        }
    </style>
    """, unsafe_allow_html=True)

    # Search bar with chatbot icon to the right
    search_col, icon_col = st.columns([4, 1])
    with search_col:
        search_query = st.text_input(
            "Search Query",
            placeholder="Search for a city...",
            key="location_search",
            help="Type to search for weather locations",
            label_visibility="collapsed"
        )
    with icon_col:
        if st.button("🤖" if not st.session_state.chat_open else "✕", key="chat_toggle", use_container_width=True):
            st.session_state.chat_open = not st.session_state.chat_open
            st.rerun()

    # Navigation buttons data
    nav_items = [
        {"name": "Overview", "icon": "📊", "desc": "Weather Overview"},
        {"name": "Hourly", "icon": "🕐", "desc": "Hourly Forecast"},
        {"name": "Daily", "icon": "📅", "desc": "Daily Forecast"},
        {"name": "Trends", "icon": "📈", "desc": "Weather Trends"},
        {"name": "Weekly", "icon": "📋", "desc": "Weekly Forecast"},
        {"name": "Model Insights", "icon": "🤖", "desc": "Model Analysis"}
    ]
    # Get current selection from session state
    if 'selected_tab' not in st.session_state:
        st.session_state.selected_tab = "Overview"

    if 'chat_open' not in st.session_state:
        st.session_state.chat_open = False

    # Create navigation buttons
    cols = st.columns(len(nav_items))
    for i, item in enumerate(nav_items):
        with cols[i]:
            if st.button(
                f"{item['icon']} {item['name']}",
                key=f"nav_{item['name']}",
                help=item['desc'],
                use_container_width=True
            ):
                st.session_state.selected_tab = item['name']
                st.rerun()

    return st.session_state.selected_tab

if __name__ == "__main__":
    render_header() 




