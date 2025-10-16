
import streamlit as st, pandas as pd, os
st.title("📊 Lab Report Analysis")
os.makedirs("data/soil_reports", exist_ok=True)
file = st.file_uploader("Upload Soil Test CSV", type=["csv"])
if file:
    df = pd.read_csv(file)
    st.write(df.head())
    save = st.button("Save to data/soil_reports")
    if save:
        df.to_csv(f"data/soil_reports/report_{int(pd.Timestamp.now().timestamp())}.csv", index=False)
        st.success("Report saved!")
