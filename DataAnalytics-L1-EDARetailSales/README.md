# 📊 Retail Sales Exploratory Data Analysis (EDA)

## 📌 Project Overview

This project performs Exploratory Data Analysis (EDA) on the Sample Superstore dataset using Python. The objective is to analyze sales performance, profitability, customer segments, and regional trends to generate meaningful business insights.

---

## 🎯 Objectives

- Understand the dataset structure
- Clean and preprocess the data
- Analyze sales and profit
- Identify top-performing categories and states
- Study monthly sales trends
- Analyze the impact of discounts on profit
- Generate business insights through visualizations

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## 📂 Project Structure

```
DataAnalytics-L1-EDARetailSales/
│
├── data/
│   └── Sample - Superstore.xls
│
├── notebooks/
│   └── Retail_Sales_EDA.ipynb
│
├── images/
│   ├── sales_by_category.png
│   ├── profit_by_category.png
│   ├── sales_by_region.png
│   ├── monthly_sales_trend.png
│   ├── correlation_heatmap.png
│   ├── top10_states.png
│   ├── top10_products.png
│   └── discount_vs_profit.png
│
├── model/
│   └── profit_model.pkl
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Running the Interactive Dashboard

This project includes a Streamlit app (`app.py`) with two tabs:

- **Explore Dashboard** — filter by Region/Category and view live sales, profit, and trend charts.
- **Profit Predictor** — enter Sales, Quantity, Discount and Category to estimate order profit using a Linear Regression model (`model/profit_model.pkl`).

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Visualizations

- Sales by Category
- Profit by Category
- Sales by Region
- Monthly Sales Trend
- Correlation Heatmap
- Top 10 States by Sales
- Top 10 Products by Sales
- Discount vs Profit

---

## 📈 Key Business Insights

- Technology generated the highest sales.
- Technology was the most profitable category.
- The West region achieved the highest sales.
- Higher discounts generally reduced profit.
- Monthly sales fluctuated throughout the year.
- A few states contributed significantly to total sales.

---

## 🤖 Profit Predictor Model

A simple Linear Regression model was trained on Sales, Quantity, Discount and Category to estimate order profit for the interactive dashboard. Discount is by far the strongest driver of loss, confirming the EDA finding that heavy discounting erodes profitability — the model is intended as an illustrative demo rather than a highly precise predictor, since Superstore profit has sharp discount-driven cliffs that a linear model can't fully capture.

---

## 📌 Conclusion

This project demonstrates how Exploratory Data Analysis (EDA) can uncover valuable business insights that support better decision-making. The analysis highlights sales trends, profitability, regional performance, and customer purchasing behavior.

---

## 👨‍💻 Author

**Khasim Basha Shaik**

Oasis Infobyte Data Analytics Internship - Level 1