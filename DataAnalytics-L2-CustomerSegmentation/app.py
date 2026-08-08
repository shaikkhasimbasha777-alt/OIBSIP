import streamlit as st
import pandas as pd
import joblib
import plotly.express as px


st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

# --- Load model & data ---
bundle = joblib.load("model/customer_segmentation_model.pkl")
kmeans = bundle["model"]
features = bundle["features"]
cluster_labels = bundle["cluster_labels"]

df = pd.read_csv("data/Mall_Customers.csv")
df["Cluster"] = kmeans.predict(df[features])
df["Segment"] = df["Cluster"].map(cluster_labels)

st.title("🧩 Customer Segmentation Dashboard")
st.markdown("Group customers using K-Means Clustering based on Annual Income and Spending Score.")

# --- Sidebar inputs ---
st.sidebar.header("Customer Profile Input")
age = st.sidebar.slider("Age", 18, 70, 30)
income = st.sidebar.slider("Annual Income (k$)", 15, 140, 60)
spending = st.sidebar.slider("Spending Score (1-100)", 1, 100, 50)

# --- Prediction ---
input_df = pd.DataFrame([[income, spending]], columns=features)
cluster = kmeans.predict(input_df)[0]
segment = cluster_labels[cluster]

col1, col2 = st.columns([1, 2])
with col1:
    st.metric("Predicted Segment", f"Cluster {cluster}")
    st.markdown(f"**Segment profile:** {segment}")
    st.markdown(f"""
    **Inputs:**
    - Age: {age}
    - Annual Income: ${income}k
    - Spending Score: {spending}
    """)

with col2:
    fig = px.scatter(df, x="Annual Income (k$)", y="Spending Score (1-100)",
                      color="Segment", title="Customer Segments (with your input highlighted)")
    fig.add_scatter(x=[income], y=[spending], mode="markers",
                     marker=dict(size=18, color="black", symbol="star"), name="Your input")
    st.plotly_chart(fig, use_container_width=True)

# --- Cluster summary ---
st.subheader("Cluster Summary")
summary = df.groupby(["Cluster", "Segment"])[["Age", "Annual Income (k$)", "Spending Score (1-100)"]].mean().round(1)
st.dataframe(summary)

# --- Raw data explorer ---
with st.expander("View raw dataset"):
    st.dataframe(df)
