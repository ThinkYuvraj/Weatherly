import streamlit as st
import pandas as pd


def render_chatbot(forecast_data):
    """Render the weather chatbot interface."""
    if 'messages' not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message['role']):
            st.markdown(message['content'])

    # Chat input
    if prompt := st.chat_input('Ask about weather: "will it rain?" "is it windy?" etc.'):
        # Add user message
        st.session_state.messages.append({'role': 'user', 'content': prompt})
        with st.chat_message('user'):
            st.markdown(prompt)

        # Generate response
        response = interpret_query(prompt.lower(), forecast_data)
        st.session_state.messages.append({'role': 'assistant', 'content': response})
        with st.chat_message('assistant'):
            st.markdown(response)

    # Clear chat
    if st.button('🗑️ Clear Chat', key='clear_chat'):
        st.session_state.messages = []
        st.rerun()

def interpret_query(query, forecast):
    """Interpret user query and generate natural language response based on forecast."""
    # Basic prompts
    if any(greeting in query for greeting in ['hi', 'hello', 'hey', 'help', 'start', 'hey weatherly', 'forecast today']):
        return "Hi! 🌤️ I'm your Weatherly assistant. Ask me about rain, wind, sun, storms, clouds, temperature! E.g., 'Will it rain?'"

    # Compute stats
    avg_temp = forecast['temperature'].mean()
    max_precip = forecast['precipitation'].max()
    avg_wind = forecast['wind_speed'].mean()
    avg_pressure = forecast['pressure'].mean()
    avg_rad = forecast['dewpoint'].mean() * 2  
    dominant_cond = forecast['condition'].mode().iloc[0] if not forecast['condition'].mode().empty else 'Cloudy'

    responses = []

    # Rain
    if any(word in query for word in ['rain', 'precip', 'wet', 'umbrella', 'drizzle', 'snow', 'hail', 'storm']):
        if max_precip > 1.0:
            responses.append('Yes, it might rain - carry an umbrella today! ☔')
        else:
            responses.append('No rain expected. Dry day! ☀️')

    # Wind
    if any(word in query for word in ['wind', 'breeze', 'gust', 'windy', 'blow', 'gale']):
        if avg_wind > 20:
            responses.append('Very windy! Hold your hat. 🌪️')
        else:
            responses.append('Calm winds. 💨')

    # Temperature
    if any(word in query for word in ['temp', 'hot', 'cold', 'temperature', 'heat', 'chill']):
        if avg_temp > 30:
            responses.append('Hot! Stay hydrated. 🔥')
        elif avg_temp < 15:
            responses.append('Chilly - layer up! ❄️')
        else:
            responses.append(f'Pleasant ~{avg_temp:.1f}°C 😊')

    # Sunny
    if 'sunny' in query:
        if avg_rad > 200:
            responses.append('Sunny! Perfect outside. 🌞')
        else:
            responses.append('Partly cloudy. 🌤️')

    # Clouds
    if 'cloud' in query:
        if avg_rad < 100:
            responses.append('Cloudy/black clouds, darker later. ☁️')
        else:
            responses.append('Some clouds. 🌥️')

    # Storm etc.
    if any(word in query for word in ['storm', 'thunder', 'hail', 'cyclone', 'tornado', 'hurricane']):
        if avg_pressure < 1000:
            responses.append('Thunderstorm risk! Stay indoors. 🌩️⚡')
        elif avg_wind > 25:
            responses.append('Stormy/windy - be cautious. 🌀')
        else:
            responses.append('No major storms. 🌤️')

    if not responses:
        responses.append(f'{dominant_cond} weather, temp {avg_temp:.1f}°C, wind {avg_wind:.1f}km/h. Ask about rain/wind! 🌤️')

    return ' '.join(responses)

if __name__ == '__main__':
    st.write('Chatbot ready.')

