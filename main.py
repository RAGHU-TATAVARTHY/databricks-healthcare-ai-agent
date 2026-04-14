import streamlit as st
import pandas as pd
import folium
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Healthcare AI Agent", layout="wide")

# ---------------- TITLE ----------------
st.title("Healthcare AI Agent")
st.write("Find hospitals and detect medical deserts using AI")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("healthcare_data.csv")

# ---------------- FILTERS ----------------
st.sidebar.header("Filters")

# Filter by desert
filter_option = st.sidebar.selectbox(
    "Filter by Medical Desert",
    ["All", "Only Safe", "Only Risky"]
)

# ---------------- AI AGENT ----------------
def healthcare_agent(df, query):
    query = query.lower()
    
    specialty_map = {
        "heart": "cardiology",
        "cardio": "cardiology",
        "child": "pediatrics",
        "pediatric": "pediatrics",
        "bone": "orthopedic",
        "ortho": "orthopedic",
        "eye": "ophthalmology",
        "teeth": "dentistry",
        "dental": "dentistry",
        "emergency": "emergency"
    }
    
    keyword = None
    for key in specialty_map:
        if key in query:
            keyword = specialty_map[key]
            break
    
    if keyword is None:
        keyword = query
    
    if "risk" in query or "desert" in query:
        return df[df["is_medical_desert"] == True]
    
    return df[df["specialties"].str.contains(keyword, na=False)]

# ---------------- SESSION ----------------
if "result" not in st.session_state:
    st.session_state.result = None

# ---------------- INPUT ----------------
query = st.text_input("Enter query (e.g., heart hospitals, risky areas):")

if query:
    result = healthcare_agent(df, query)
    st.session_state.result = result

# ---------------- APPLY FILTER ----------------
if st.session_state.result is not None:
    
    result = st.session_state.result.copy()
    
    if filter_option == "Only Safe":
        result = result[result["is_medical_desert"] == False]
    elif filter_option == "Only Risky":
        result = result[result["is_medical_desert"] == True]

    st.subheader("Results")
    st.dataframe(result[["name", "specialties", "is_medical_desert"]])

    # ---------------- CHART ----------------
    st.subheader("Risk Distribution")
    st.bar_chart(result["is_medical_desert"].value_counts())

    # ---------------- REAL MAP ----------------
    st.subheader("Hospital Map")

    # Approx city → coordinates mapping (Ghana)
    city_coords = {
        "accra": [5.6037, -0.1870],
        "kumasi": [6.6885, -1.6244],
        "tamale": [9.4034, -0.8424],
        "takoradi": [4.8845, -1.7554],
        "cape coast": [5.1053, -1.2466]
    }

    m = folium.Map(location=[7.9, -1.0], zoom_start=6)
    marker_cluster = MarkerCluster().add_to(m)

    for _, row in result.iterrows():
        
        color = "red" if row["is_medical_desert"] else "green"
        
        city = str(row.get("address_city", "")).lower()
        
        if city in city_coords:
            lat, lon = city_coords[city]
        else:
            lat, lon = 7.9, -1.0  # fallback
        
        folium.Marker(
            location=[lat, lon],
            popup=row["name"],
            icon=folium.Icon(color=color)
        ).add_to(marker_cluster)

    st_folium(m, width=900, height=500)