# Customer Segmentation Analysis using K-Means Clustering

## 📌 Project Overview

This project performs Customer Segmentation using the K-Means Clustering algorithm. The goal is to group customers based on their Annual Income and Spending Score to help businesses understand customer behavior and improve marketing strategies.

---

## 🎯 Objectives

- Explore customer data
- Perform data cleaning
- Visualize customer demographics
- Apply the Elbow Method
- Build a K-Means clustering model
- Identify customer segments
- Generate business insights

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

---

## 📂 Project Structure

```
DataAnalytics-L2-CustomerSegmentation/
│
├── data/
│   ├── Mall_Customers.csv
│   └── cluster_summary.csv
│
├── notebooks/
│   └── Customer_Segmentation.ipynb
│
├── images/
│   ├── gender_distribution.png
│   ├── age_distribution.png
│   ├── annual_income_distribution.png
│   ├── spending_score_distribution.png
│   ├── age_vs_spending_score.png
│   ├── income_vs_spending_score.png
│   ├── elbow_method.png
│   └── customer_segments.png
│
├── model/
│   └── customer_segmentation_model.pkl
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Running the Interactive Dashboard

This project includes a Streamlit app (`app.py`) that lets you enter a customer's Age, Annual Income and Spending Score and instantly see which of the 5 K-Means segments (`model/customer_segmentation_model.pkl`) they fall into, highlighted on the segment scatter plot alongside a cluster summary table.

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Key Insights

- Five distinct customer segments were identified.
- High-income, high-spending customers are the most valuable.
- High-income, low-spending customers have growth potential.
- Low-income, high-spending customers respond well to promotions.
- Customer segmentation enables targeted marketing.

---

## 👨‍💻 Author

**Khasim Basha Shaik**

Oasis Infobyte Data Analytics Internship - Level 2