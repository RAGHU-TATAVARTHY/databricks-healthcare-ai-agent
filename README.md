**Healthcare AI Agent**

**Overview**
This project is an AI-powered healthcare analysis system that processes hospital data to identify available medical services and detect underserved regions (medical deserts). It enables users to search healthcare facilities using natural language queries and visualize results through charts and maps.

**Features**
Natural language search for hospitals
Medical desert detection (risk analysis)
Data visualization (charts)
Interactive map of healthcare facilities
Web-based application using Streamlit

**How It Works**
Data is cleaned and processed using Databricks
Key medical capabilities (ICU, MRI, Surgery) are extracted
Hospitals are classified as safe or medical desert
AI agent interprets user queries and retrieves results
Results are displayed using charts and maps

**Tech Stack**
Python
Databricks
Pandas
Streamlit
Folium

**Run Locally**
pip install -r requirements.txt
streamlit run main.py

**Deployment**
The application can be deployed using Streamlit Cloud for public access.

**Use Cases**
Identify healthcare gaps in regions,
Assist NGOs and policymakers,
Improve healthcare resource allocation

**Example Queries**
heart problem hospitals
child care centers
show risky areas
bone fracture treatment
