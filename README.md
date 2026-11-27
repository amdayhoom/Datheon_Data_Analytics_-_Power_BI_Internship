# Datheon Data Analytics & Power BI Internship 🚀

Welcome to my project repository for the Datheon Data Analytics & Power BI Internship (Cohort 2026). 

This repository contains my deliverables, code, and dashboards built under the "Learn → Build → Deploy → Prove" framework. My work focuses on extracting actionable business insights through Python data wrangling and interactive Power BI visualizations.

## 📂 Repository Contents

### 📌 Task 1: Exploratory Data Analysis (EDA) on Superstore Retail Sales
* Objective: Perform data wrangling, missing-value profiling, and uncover commercial sales distributions.
* Tools Used: Python (Pandas, Matplotlib, Seaborn), Jupyter Notebook.
* Key Deliverables: 
  * Data cleaning and date parsing (Year-Month extraction).
  * Aggregate analysis of Sales & Profit by Product Category, Region, and Customer Segment.
  * Visualizations: Monthly sales velocity trends and discount-vs-profit scatter plots.
  * *Files:* Task1_EDA_Superstore.ipynb

### 📌 Task 2: Interactive Power BI Executive Sales & Profit Dashboard
* Objective: Transform raw sales records into an interactive executive dashboard.
* Tools Used: Power BI Desktop, DAX, Power Query.
* Key Deliverables:
  * Data modeling using a Star Schema (Fact Orders, Dim Customer, Dim Product, Dim Date).
  * Custom DAX measures including [Total Sales], [Total Profit], [Profit Margin %], and [YoY Sales Growth %].
  * Interactive visuals: KPI Cards, Monthly Sales Waterfall/Line Chart, Category & Sub-Category Treemap, and dynamic Region Slicers.
  * *Files:* Task2_Superstore_Dashboard.pbix, Task2_Superstore_Dashboard.pdf

### 📌 Task 3: Customer Cohort & Churn Analytics
* Objective: Analyze telecom/SaaS customer retention behavior to compute retention curves and churn probability.
* Tools Used: Python (Pandas, Plotly), Power BI Desktop.
* Key Deliverables:
  * Baseline Churn Rate calculation and customer segmentation into tenure cohorts (e.g., 0-12 months, 13-24 months).
  * Identification of high-risk segments (e.g., Fiber Optic users without tech support).
  * Visualizations: Churn heatmaps and a comprehensive churn analysis report.
  * *Files:* Task3_Customer_Cohort_&_Churn_Analytics.ipynb, Task3_Customer_Cohort_&_Churn_Analytics_Dashboard.pbix

## 📁 Datasets Used
* superstore_sales.csv - Retail sales data for Tasks 1 & 2.
* telco_customer_churn.csv - Telecom customer data for Task 3.

## 🛠 Tech Stack & Skills Applied
* Languages: Python, DAX
* Libraries: Pandas, Seaborn, Matplotlib, Plotly
* BI Tools: Power BI Desktop, Power Query
* Concepts: Data Cleaning, Star Schema Modeling, KPI Development, Cohort Analysis, Business Storytelling.

---
*Created as part of the Datheon Academic & Admissions Directorate Virtual Engineering Residency.*
