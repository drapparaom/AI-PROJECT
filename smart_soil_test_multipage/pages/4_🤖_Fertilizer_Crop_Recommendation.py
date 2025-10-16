
import streamlit as st, pandas as pd, joblib, os
st.title("🤖 Fertilizer & Crop Recommendation")
model_path = "data/ml_model.joblib"
if not os.path.exists(model_path):
    st.warning("Run train_model.py first to generate model!")
else:
    model = joblib.load(model_path)
    st.sidebar.header("Input Parameters")
    pH = st.sidebar.slider("pH", 4.0, 9.0, 6.5)
    N = st.sidebar.slider("Nitrogen (%)", 0.1, 1.0, 0.4)
    P = st.sidebar.slider("Phosphorus (ppm)", 10, 60, 25)
    K = st.sidebar.slider("Potassium (ppm)", 50, 250, 150)
    moisture = st.sidebar.slider("Moisture (%)", 10, 40, 20)
    X = pd.DataFrame([[pH,N,P,K,moisture]], columns=["pH","N","P","K","moisture"])
    pred = model.predict(X)[0]
    st.metric("Recommended Fertilizer (kg/ha)", f"{pred:.2f}")
    st.success("Recommendation generated successfully!")
