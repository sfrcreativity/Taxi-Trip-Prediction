import streamlit as st
import pandas as pd
from streamlit_folium import st_folium
import folium
from geopy.distance import geodesic

st.set_page_config(layout="wide")
st.title("📍 Pakistan City Distance Calculator (CSV + Folium)")

# Load cities CSV
df = pd.read_csv("pak_cities.csv")   # make sure file is in the same folder

# Dropdown lists
start_city = st.selectbox("Select Starting City", df["city"])
end_city = st.selectbox("Select Ending City", df["city"])

# Get coordinates
start_row = df[df["city"] == start_city].iloc[0]
end_row = df[df["city"] == end_city].iloc[0]

start_point = (start_row["lat"], start_row["lon"])
end_point = (end_row["lat"], end_row["lon"])

# Map centered on Pakistan
m = folium.Map(location=[30.5, 71.5], zoom_start=6)

# Markers
folium.Marker(start_point, popup=f"Start: {start_city}", icon=folium.Icon(color="green")).add_to(m)
folium.Marker(end_point, popup=f"End: {end_city}", icon=folium.Icon(color="red")).add_to(m)

# Route line
#folium.PolyLine([start_point, end_point], color="blue", weight=4).add_to(m)

# Show map
st_folium(m, height=500, width=900)

# Distance calculation
distance_km = geodesic(start_point, end_point).km

st.success(f"📏 Distance from **{start_city} → {end_city}** = **{distance_km:.2f} km**")
