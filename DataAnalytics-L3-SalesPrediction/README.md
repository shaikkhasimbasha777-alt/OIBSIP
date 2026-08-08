# 📈 Sales Prediction Using Machine Learning

## 📌 Project Overview

This project uses Linear Regression to predict product sales based on TV, Radio, and Newspaper advertising budgets.

---

## 🎯 Objectives

- Load and clean the advertising dataset
- Perform exploratory data analysis
- Analyze correlations between advertising channels and sales
- Train a Linear Regression model
- Predict sales
- Evaluate model performance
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
DataAnalytics-L3-SalesPrediction/
│
├── data/
│   ├── Advertising.csv
│   └── predicted_sales.csv
│
├── notebooks/
│   └── Sales_Prediction.ipynb
│
├── model/
│   └── sales_model.pkl
│
├── images/
│   ├── tv_vs_sales.png
│   ├── radio_vs_sales.png
│   ├── newspaper_vs_sales.png
│   ├── correlation_heatmap.png
│   └── actual_vs_predicted_sales.png
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Run the App

This project includes a Streamlit dashboard (`app.py`) that lets you interactively predict sales from advertising budgets, using the same dataset and trained model as the notebook.

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app will open in your browser. Use the sidebar sliders to set TV, Radio, and Newspaper budgets and see the predicted sales update live, along with a TV-vs-Sales regression chart and the raw dataset.

---

## 📊 Key Insights

- TV advertising has the strongest impact on sales.
- Radio advertising positively influences sales.
- Newspaper advertising has the weakest influence.
- The Linear Regression model predicts sales with good accuracy.

---

## 👨‍💻 Author

**Khasim Basha Shaik**

Oasis Infobyte Data Analytics Internship