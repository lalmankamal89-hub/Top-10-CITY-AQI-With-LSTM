import datetime
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="India AQI Forecast Dashboard",
    page_icon="🌫️",
    layout="wide",
)

CITIES = {
    "Delhi":       {"aqi": 320, "pm25": 180, "pm10": 280, "no2": 45, "so2": 15, "co": 1.8, "o3": 60, "temp": 28},
    "Mumbai":      {"aqi": 140, "pm25": 65,  "pm10": 110, "no2": 30, "so2": 10, "co": 0.9, "o3": 40, "temp": 31},
    "Kolkata":     {"aqi": 180, "pm25": 95,  "pm10": 160, "no2": 35, "so2": 12, "co": 1.2, "o3": 45, "temp": 30},
    "Bengaluru":   {"aqi": 75,  "pm25": 25,  "pm10": 55,  "no2": 15, "so2": 6,  "co": 0.5, "o3": 30, "temp": 24},
    "Chennai":     {"aqi": 90,  "pm25": 35,  "pm10": 65,  "no2": 18, "so2": 8,  "co": 0.6, "o3": 35, "temp": 32},
    "Hyderabad":   {"aqi": 120, "pm25": 55,  "pm10": 95,  "no2": 22, "so2": 9,  "co": 0.8, "o3": 38, "temp": 29},
    "Pune":        {"aqi": 110, "pm25": 48,  "pm10": 85,  "no2": 20, "so2": 7,  "co": 0.7, "o3": 35, "temp": 27},
    "Ahmedabad":   {"aqi": 210, "pm25": 115, "pm10": 195, "no2": 38, "so2": 14, "co": 1.5, "o3": 50, "temp": 33},
    "Surat":       {"aqi": 135, "pm25": 60,  "pm10": 105, "no2": 25, "so2": 11, "co": 0.9, "o3": 42, "temp": 32},
    "Jaipur":      {"aqi": 165, "pm25": 85,  "pm10": 150, "no2": 28, "so2": 10, "co": 1.1, "o3": 48, "temp": 30},
}

def aqi_category(value):
    if value <= 50:
        return "Good"
    if value <= 100:
        return "Satisfactory"
    if value <= 200:
        return "Moderate"
    if value <= 300:
        return "Poor"
    if value <= 400:
        return "Very Poor"
    return "Severe"

def generate_demo_forecast(city, start_date):
    """Create deterministic demonstration values; not a trained-model forecast."""
    base = CITIES[city]
    rng = np.random.default_rng(list(CITIES).index(city))
    rows = []
    for day in range(1, 8):
        factor = 1 + 0.05 * np.sin((day - 1) * 0.8) + rng.uniform(-0.08, 0.08)
        rows.append({
            "Date": start_date + datetime.timedelta(days=day),
            "AQI": max(0, int(base["aqi"] * factor)),
            "PM2.5 (µg/m³)": round(base["pm25"] * factor, 1),
            "PM10 (µg/m³)": round(base["pm10"] * factor, 1),
            "NO2 (µg/m³)": round(base["no2"] * factor, 1),
            "SO2 (µg/m³)": round(base["so2"] * factor, 1),
            "CO (mg/m³)": round(base["co"] * factor, 2),
            "O3 (µg/m³)": round(base["o3"] * factor, 1),
            "Temperature (°C)": round(base["temp"] + rng.uniform(-2, 2), 1),
        })
    return pd.DataFrame(rows)

st.title("🇮🇳 India AQI Forecast Dashboard")
st.caption("Seven-day air-quality demonstration dashboard for 10 Indian cities")

with st.sidebar:
    st.header("Forecast settings")
    city = st.selectbox("Select city", list(CITIES.keys()))
    start_date = st.date_input("Forecast starting date", value=datetime.date.today())
    st.markdown("---")
    st.info("This version uses the illustrative city baseline values from the supplied notebook. It does not fetch live AQI data or load a trained LSTM model.")

forecast = generate_demo_forecast(city, start_date)
tomorrow = forecast.iloc[0]

st.subheader(f"Tomorrow's demonstration values — {city}")
metrics = st.columns(4)
metrics[0].metric("AQI", int(tomorrow["AQI"]), aqi_category(tomorrow["AQI"]))
metrics[1].metric("PM2.5", f'{tomorrow["PM2.5 (µg/m³)"]} µg/m³')
metrics[2].metric("PM10", f'{tomorrow["PM10 (µg/m³)"]} µg/m³')
metrics[3].metric("Temperature", f'{tomorrow["Temperature (°C)"]} °C')

metrics2 = st.columns(4)
metrics2[0].metric("NO₂", f'{tomorrow["NO2 (µg/m³)"]} µg/m³')
metrics2[1].metric("SO₂", f'{tomorrow["SO2 (µg/m³)"]} µg/m³')
metrics2[2].metric("CO", f'{tomorrow["CO (mg/m³)"]} mg/m³')
metrics2[3].metric("O₃", f'{tomorrow["O3 (µg/m³)"]} µg/m³')

st.subheader("Seven-day AQI trend")
fig = px.line(
    forecast, x="Date", y="AQI", markers=True,
    title=f"Illustrative AQI trend — {city}",
    labels={"Date": "Date", "AQI": "AQI"},
)
fig.update_layout(hovermode="x unified")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Seven-day pollutant trends")
pollutants = ["PM2.5 (µg/m³)", "PM10 (µg/m³)", "NO2 (µg/m³)", "SO2 (µg/m³)", "CO (mg/m³)", "O3 (µg/m³)"]
pollutant_choice = st.selectbox("Choose parameter", pollutants)
pollutant_fig = px.line(forecast, x="Date", y=pollutant_choice, markers=True)
st.plotly_chart(pollutant_fig, use_container_width=True)

st.subheader("Complete forecast table")
display_df = forecast.copy()
display_df["AQI Category"] = display_df["AQI"].map(aqi_category)
st.dataframe(display_df, use_container_width=True, hide_index=True)

csv = forecast.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download forecast as CSV",
    data=csv,
    file_name=f"{city.lower()}_aqi_demo_forecast.csv",
    mime="text/csv",
)

st.warning(
    "Important: Values shown are synthetic demonstrations based on fixed example baselines, "
    "not measured air quality, official forecasts, or predictions produced by the LSTM + Attention model. "
    "Do not use them for health or safety decisions."
)
st.caption("Project interface adapted from the supplied AQI LSTM-Attention notebook.")
