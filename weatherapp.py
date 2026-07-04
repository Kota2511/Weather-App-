import streamlit as st
import requests

API_KEY = "65afefef1905872243ecc8c104298514"

st.set_page_config(page_title="Weather App", page_icon="🌦")

st.title("🌦 Weather Forecast App")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        st.success("Weather Details")

        st.write("📍 City:", data["name"])
        st.write("🌡 Temperature:", data["main"]["temp"], "°C")
        st.write("💧 Humidity:", data["main"]["humidity"], "%")
        st.write("☁ Weather:", data["weather"][0]["description"])
        st.write("🌬 Wind Speed:", data["wind"]["speed"], "m/s")

    else:
        st.error("Invalid City Name")