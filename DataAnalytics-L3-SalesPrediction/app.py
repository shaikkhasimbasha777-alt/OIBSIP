import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(page_title="Sales Prediction Dashboard", layout="wide")

# --- Load model & data ---
model = joblib.load("model/sales_model.pkl")
df = pd.read_csv("data/Advertising.csv")

st.title("📈 Sales Prediction Dashboard")
st.markdown("Predict product sales based on advertising spend using Linear Regression.")

# --- Sidebar inputs ---
st.sidebar.header("Advertising Budget Input")
tv = st.sidebar.slider("TV Budget ($k)", 0.0, 300.0, 150.0)
radio = st.sidebar.slider("Radio Budget ($k)", 0.0, 50.0, 25.0)
newspaper = st.sidebar.slider("Newspaper Budget ($k)", 0.0, 120.0, 30.0)

# --- Prediction ---
input_df = pd.DataFrame([[tv, radio, newspaper]], columns=["TV", "Radio", "Newspaper"])
prediction = model.predict(input_df)[0]

col1, col2 = st.columns([1, 2])
with col1:
    st.metric("Predicted Sales", f"{prediction:.2f} units")
    st.markdown(f"""
    **Inputs:**
    - TV: ${tv}k
    - Radio: ${radio}k
    - Newspaper: ${newspaper}k
    """)

with col2:
    fig = px.scatter(df, x="TV", y="Sales", trendline="ols",
                      title="TV Spend vs Sales (with regression trend)")
    st.plotly_chart(fig, use_container_width=True)

# --- Raw data explorer ---
with st.expander("View raw dataset"):
    st.dataframe(df)
