import streamlit as st
import requests
import pandas as pd
from plotting import plot_dual_diagrams

st.set_page_config(page_title="Regenerative Cycle Client", layout="wide")

st.title("🏭 Regenerative Steam Cycle ")
st.markdown("Frontend: **Streamlit** | Backend: **FastAPI**")

# --- Sidebar Inputs ---
st.sidebar.header("Cycle Inputs")
P_boiler = st.sidebar.number_input("Boiler Pressure (bar)", value=30.0)
T_superheat = st.sidebar.number_input("Boiler Temp (°C)", value=450.0)
P_cond = st.sidebar.number_input("Condenser Pressure (bar)", value=0.04, format="%.3f")

# Define your API URL (Localhost)
API_URL = "http://127.0.0.1:8000/calculate"

if st.sidebar.button("Solve"):
    # 1. Prepare the JSON payload
    payload = {
        "P_boiler": P_boiler,
        "T_superheat": T_superheat,
        "P_cond": P_cond
    }
    
    try:
        with st.spinner("Waiting for Backend Response..."):
            # 2. POST request to FastAPI
            response = requests.post(API_URL, json=payload)
            
        if response.status_code == 200:
            results = response.json()
            
            # 3. Display Results
            col1, col2, col3 = st.columns(3)
            col1.metric("Efficiency", f"{results['Efficiency']*100:.2f} %")
            col2.metric("SSC", f"{results['SSC']:.2f} kg/kWh")
            col3.metric("Net Work", f"{3600/results['SSC']:.1f} kJ/kg")
            
            st.divider()
            
            c1, c2 = st.columns([1, 2])
            with c1:
                st.subheader("Backend Data")
                st.write("Bleed Pressures (bar):")
                st.dataframe(results['Bleed_P_bar'])
                st.write("Mass Fractions:")
                st.dataframe(results['Mass_Fractions'])

            with c2:
                st.subheader("Visualization")
                # Import the new function name
                from plotting import plot_dual_diagrams 
                
                # Plot
                fig = plot_dual_diagrams(results)
                st.pyplot(fig)
        else:
            st.error(f"API Error: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        st.error("🚨 Could not connect to Backend! Is `api.py` running?")