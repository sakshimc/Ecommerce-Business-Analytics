# E-Commerce Business Analytics

## 📌 Project Overview

E-Commerce Business Analytics is a data analytics project focused on analyzing e-commerce sales, customer behavior, product performance, and delivery efficiency.

The project uses Python, SQL, and Microsoft Power BI to clean, process, analyze, and visualize data, transforming raw datasets into meaningful business insights.

## 🎯 Project Objectives

- Analyze overall e-commerce sales and revenue performance.
- Understand customer purchasing behavior.
- Identify top-performing product categories.
- Analyze order statuses and delivery performance.
- Track monthly revenue trends.
- Build an interactive dashboard to support data-driven decision-making.

## 🛠️ Technologies Used

- **Python:** Data cleaning and exploratory data analysis.
- **SQL:** Data querying and analysis.
- **Microsoft Power BI:** Interactive dashboard development.
- **DAX:** Calculated measures and bu
siness metrics.
- **Pandas:** Data manipulation and preprocessing.
- **Jupyter Notebook:** EDA(Exploratory data analysis)

## 📂 Project Structure

```text
Ecommerce-Business-Analytics/
│
├── dataset/
│   ├── raw/
│   └── cleaned/
│       ├── dim_customers.csv
│       ├── dim_products.csv
│       ├── dim_sellers.csv
│       ├── fact_order_items.csv
│       ├── fact_orders.csv
│       └── fact_payments.csv
│
├── powerbi/
│   └── e-commerce_business_analysis.pbix
│
├── python/
│   ├── data_cleaning.py
│   ├── eda_analysis.ipynb
│   └── import_to_mysql.py
│
├── reports/
│   └── business_insights.md
│
├── screenshots/
│   └── dashboard.png
│
├── sql/
│   └── ecommerce_analysis.sql
│
└── README.md
```

## 📊 Power BI Dashboard

The interactive dashboard provides an overview of e-commerce business performance through:

### Key Performance Indicators (KPIs)
- Total Revenue
- Total Orders
- Total Customers
- Products Sold
- Average Order Value
- Average Review Score
- Late Delivery Percentage

### Visualizations
- Monthly Revenue Trend
- Orders by Status
- Revenue by Product Category
- Monthly Late Deliveries

### Interactive Filters
- Year
- Order Status
- Product Category

## 📈 Data Analysis

The project includes:
- Data cleaning and preprocessing using Python.
- Exploratory Data Analysis (EDA).
- SQL-based data analysis.
- Data modeling using fact and dimension tables.
- DAX measures for calculating business KPIs.
- Interactive data visualization using Power BI.

## 📷 Dashboard Preview

![E-Commerce Sales Dashboard](screenshots/dashboard.png)

## 🚀 How to Run the Project

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder.

3. Install the required Python libraries:

   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

4. Explore the Python scripts and Jupyter Notebook.

5. Open the SQL file to explore the analytical queries.

6. Open the `.pbix` file using Microsoft Power BI Desktop to explore the interactive dashboard.

Note: Update dataset paths and database connection settings if required. The Power BI report may require the source datasets to be available at the configured paths.

## 💡 Key Learning Outcomes

- Practical experience in data cleaning and preprocessing.
- Understanding relational data modeling.
- Writing SQL queries for business analysis.
- Creating DAX measures in Power BI.
- Developing interactive dashboards.
- Converting raw data into meaningful business insights.

## 👩‍💻 Author

**Sakshi M C**

Computer Science and Design Engineering Student

