
import streamlit as st, json, os
st.title("📋 Admin Dashboard")
def load(path):
    try: return json.load(open(path))
    except: return []
st.subheader("Registered Farmers")
st.table(load("data/users.json"))
st.subheader("Bookings")
st.table(load("data/bookings.json"))
st.subheader("Tickets")
st.table(load("data/tickets.json"))
reports = os.listdir("data/soil_reports") if os.path.exists("data/soil_reports") else []
st.subheader("Soil Reports Available")
st.write(reports)
