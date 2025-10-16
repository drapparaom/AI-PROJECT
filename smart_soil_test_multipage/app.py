import streamlit as st
st.set_page_config(page_title="Smart Soil Test System", layout="wide")
st.title("🌱 Smart Soil Test System — Multipage Streamlit App")
st.markdown("""
Welcome to the Smart Soil Testing Platform.  
Navigate through the sidebar to explore:
- Farmer Onboarding  
- Soil Sample Booking  
- Lab Report Analysis  
- Fertilizer & Crop Recommendation  
- Support Ticket System  
- Admin Dashboard  
""")
st.info("Tip: Run `python train_model.py` once to generate the ML model before using recommendations.")
