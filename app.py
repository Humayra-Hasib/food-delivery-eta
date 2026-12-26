
import streamlit as st
import pandas as pd
import joblib

saved = joblib.load("delivery_model.pkl")
st.title("Food Delivery ETA Estimator")

row = {
    "Distance_km": st.number_input("Distance (km)", 0.5, 20.0, 5.0),
    "Preparation_Time_min": st.number_input("Preparation time (min)", 5, 30, 15),
    "Courier_Experience_yrs": st.number_input("Courier experience (years)", 0, 10, 3)
}
for col, values in saved["options"].items():
    row[col] = st.selectbox(col.replace("_", " "), values)

sla = st.number_input("SLA limit (min)", 20, 120, 60)

if st.button("Predict"):
    eta = saved["model"].predict(pd.DataFrame([row]))[0]
    st.metric("Estimated delivery time", f"{eta:.0f} minutes")
    if eta > sla:
        st.error("SLA delay warning: expected to exceed the limit.")
    else:
        st.success("Expected to be within the SLA limit.")
