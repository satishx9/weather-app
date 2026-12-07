
import streamlit as st
import requests

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"

# Page configuration
st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️",
    layout="centered"
)

# Application title
st.title("🌤️ Weather Application")
st.write("Check real-time weather information for any city.")

# City input
city = st.text_input(
    "Enter city name",
    placeholder="Example: Hyderabad"
)

# Button
if st.button("Get Weather"):

    if not city.strip():
        st.warning("Please enter a city name.")

    else:
        try:
            response = requests.get(
                f"{BACKEND_URL}/weather",
                params={"city": city.strip()},
                timeout=15
            )

            if response.status_code == 200:

                data = response.json()

                st.success(f"Weather in {data['city']}")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Temperature",
                        f"{data['temperature_celsius']} °C"
                    )

                    st.metric(
                        "Humidity",
                        f"{data['humidity_percent']}%"
                    )

                with col2:
                    st.metric(
                        "Feels Like",
                        f"{data['feels_like_celsius']} °C"
                    )

                    st.metric(
                        "Wind Speed",
                        f"{data['wind_speed_mps']} m/s"
                    )

                st.subheader("Weather Conditions")

                st.write(
                    f"**Condition:** {data['condition']}"
                )

                st.write(
                    f"**Description:** {data['description']}"
                )

                st.write(
                    f"**Country:** {data['country']}"
                )

            else:
                try:
                    error_message = response.json().get(
                        "detail", "Unable to fetch weather."
                    )
                except ValueError:
                    error_message = "Unexpected response from backend."

                st.error(error_message)

        except requests.exceptions.RequestException:
            st.error(
                "Unable to connect to the backend. "
                "Make sure FastAPI is running."
            )
