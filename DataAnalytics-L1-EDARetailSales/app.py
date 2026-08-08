import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

st.set_page_config(page_title="Retail Sales EDA Dashboard", layout="wide")

# --- Load data & model ---
@st.cache_data
def load_data():
    df = pd.read_excel("data/Sample - Superstore.xls")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df

df = load_data()
bundle = joblib.load("model/profit_model.pkl")
model = bundle["model"]
feature_cols = bundle["feature_cols"]
categories = bundle["categories"]

st.title("🛒 Retail Sales EDA Dashboard")
st.markdown("Explore the Sample Superstore dataset and estimate order profit using a simple Linear Regression model.")

tab1, tab2 = st.tabs(["📊 Explore Dashboard", "🔮 Profit Predictor"])

# --- Tab 1: Explore Dashboard ---
with tab1:
    st.sidebar.header("Filters")
    region_filter = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=list(df["Region"].unique()))
    category_filter = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=list(df["Category"].unique()))

    filtered = df[df["Region"].isin(region_filter) & df["Category"].isin(category_filter)]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sales", f"${filtered['Sales'].sum():,.0f}")
    col2.metric("Total Profit", f"${filtered['Profit'].sum():,.0f}")
    col3.metric("Total Orders", f"{filtered['Order ID'].nunique():,}")
    col4.metric("Avg Discount", f"{filtered['Discount'].mean():.1%}")

    c1, c2 = st.columns(2)
    with c1:
        sales_by_cat = filtered.groupby("Category", as_index=False)["Sales"].sum()
        fig1 = px.bar(sales_by_cat, x="Category", y="Sales", title="Sales by Category", color="Category")
        st.plotly_chart(fig1, use_container_width=True)

    with c2:
        sales_by_region = filtered.groupby("Region", as_index=False)["Sales"].sum()
        fig2 = px.bar(sales_by_region, x="Region", y="Sales", title="Sales by Region", color="Region")
        st.plotly_chart(fig2, use_container_width=True)

    monthly = filtered.set_index("Order Date").resample("ME")["Sales"].sum().reset_index()
    fig3 = px.line(monthly, x="Order Date", y="Sales", title="Monthly Sales Trend")
    st.plotly_chart(fig3, use_container_width=True)

    top_states = filtered.groupby("State", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False).head(10)
    fig4 = px.bar(top_states, x="Sales", y="State", orientation="h", title="Top 10 States by Sales")
    fig4.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig4, use_container_width=True)

    with st.expander("View raw dataset"):
        st.dataframe(filtered)

# --- Tab 2: Profit Predictor ---
with tab2:
    st.markdown("Estimate the profit of an order based on Sales, Quantity, Discount and Category, using a Linear Regression model trained on the Superstore dataset.")
    st.caption(f"Model performance on held-out test data — R²: {bundle['r2']:.2f}, MAE: ${bundle['mae']:.2f}. "
               "Note: Superstore profit is driven by steep discount cliffs, so this simple linear model is illustrative rather than highly precise.")

    st.sidebar.header("Order Details") if False else None
    c1, c2 = st.columns([1, 2])
    with c1:
        sales = st.slider("Sales ($)", 1.0, 5000.0, 250.0)
        quantity = st.slider("Quantity", 1, 15, 3)
        discount = st.slider("Discount", 0.0, 0.8, 0.2)
        category = st.selectbox("Category", categories)

        input_row = {col: 0 for col in feature_cols}
        input_row["Sales"] = sales
        input_row["Quantity"] = quantity
        input_row["Discount"] = discount
        cat_col = f"Category_{category}"
        if cat_col in input_row:
            input_row[cat_col] = 1

        input_df = pd.DataFrame([input_row])[feature_cols]
        prediction = model.predict(input_df)[0]

        st.metric("Predicted Profit", f"${prediction:,.2f}")

    with c2:
        fig = px.scatter(df, x="Discount", y="Profit", color="Category",
                          title="Discount vs Profit (with your input highlighted)")
        fig.add_scatter(x=[discount], y=[prediction], mode="markers",
                         marker=dict(size=16, color="black", symbol="star"), name="Your input")
        st.plotly_chart(fig, use_container_width=True)
