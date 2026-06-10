# 🚀 ML-Ready Data Warehouse using SQL & Python

## 📌 Project Overview

The **ML-Ready Data Warehouse** project demonstrates how raw transactional sales data can be transformed into a structured, machine-learning-ready dataset using **Python, SQL, SQLite, and Pandas**.

This project simulates a real-world data engineering workflow where raw CSV data is ingested into a database, analyzed using SQL queries, transformed through feature engineering, and exported for machine learning applications.

---

## 🎯 Project Objectives

✅ Build a centralized data warehouse using SQLite

✅ Load and store raw sales transaction data

✅ Perform SQL-based analytics and aggregations

✅ Generate customer-level ML features

✅ Export a machine-learning-ready dataset

✅ Implement data quality validation checks

---

## 🛠️ Tech Stack

| Technology | Purpose                             |
| ---------- | ----------------------------------- |
| 🐍 Python  | Data Processing & ETL               |
| 🐼 Pandas  | Data Manipulation                   |
| 🗄️ SQLite | Database Storage                    |
| 📊 SQL     | Data Analysis & Feature Engineering |
| 📄 CSV     | Input & Output Dataset              |

---

## 🏗️ Project Architecture

```text
Raw Sales Data (CSV)
          │
          ▼
Data Loading (Python)
          │
          ▼
SQLite Database
          │
          ▼
SQL Analytics
          │
          ▼
Feature Engineering
          │
          ▼
ML-Ready Dataset
          │
          ▼
Export CSV
```

---

## 📂 Project Structure

```text
ML_DATA_WAREHOUSE
│
├── data
│   └── sales_data.csv
│
├── database
│   └── warehouse.db
│
├── output
│   └── ml_dataset.csv
│
├── sql
│   ├── analytics.sql
│   ├── features.sql
│   └── create_tables.sql
│
├── scripts
│   ├── load_data.py
│   ├── query_data.py
│   ├── generate_features.py
│   ├── export_dataset.py
│   ├── run_analytics.py
│   ├── run_features.py
│   └── data_quality_check.py
│
├── requirements.txt
└── README.md
```

---

## 🔄 ETL Pipeline

### 📥 Extract

Raw sales data is collected from:

```text
sales_data.csv
```

### 🔧 Transform

Data transformations include:

* Customer-level aggregation
* Sales summarization
* Feature engineering
* Data quality validation

### 📤 Load

The transformed data is stored in:

```text
warehouse.db
```

and exported as:

```text
ml_dataset.csv
```

---

## 📊 SQL Operations Performed

### SELECT

Retrieve data from database tables.

### WHERE

Filter records based on conditions.

### GROUP BY

Aggregate transaction data into customer-level insights.

### ORDER BY

Sort records for analysis.

### Aggregate Functions

```sql
COUNT()
SUM()
AVG()
MAX()
MIN()
```

---

## 🤖 Feature Engineering

The following machine-learning features were generated:

| Feature      | Description             |
| ------------ | ----------------------- |
| total_orders | Total customer orders   |
| total_sales  | Total customer spending |
| avg_sales    | Average order value     |
| max_sale     | Highest purchase value  |
| min_sale     | Lowest purchase value   |

### Example

#### Raw Data

| Customer | Sales |
| -------- | ----- |
| John     | 100   |
| John     | 200   |
| John     | 150   |

#### ML Feature Table

| Customer | Total Orders | Total Sales | Avg Sales |
| -------- | ------------ | ----------- | --------- |
| John     | 3            | 450         | 150       |

---

## 🔍 Data Quality Checks

The project includes automated validation for:

✅ Missing Values

✅ Duplicate Records

✅ Dataset Dimensions

✅ Column Verification

---

## ▶️ How to Run the Project

### 1️⃣ Clone Repository

```bash
git clone <repository-url>
cd ML_DATA_WAREHOUSE
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Load Data into Database

```bash
python scripts/load_data.py
```

### 4️⃣ Run Analytics Query

```bash
python scripts/run_analytics.py
```

### 5️⃣ Generate ML Features

```bash
python scripts/generate_features.py
```

### 6️⃣ Export ML Dataset

```bash
python scripts/export_dataset.py
```

### 7️⃣ Run Data Quality Checks

```bash
python scripts/data_quality_check.py
```

---

## 📈 Business Insights Generated

The project enables analysis of:

* Top spending customers
* Customer purchasing behavior
* Average transaction values
* Customer order frequency
* Revenue contribution analysis

---

## 💼 Resume Highlights

* Built an end-to-end ML-ready data warehouse using Python, SQL, and SQLite.
* Designed ETL pipelines for transactional sales data processing.
* Performed SQL-based feature engineering using aggregate functions.
* Generated customer-level analytical datasets for machine learning workflows.
* Implemented automated data quality validation checks.
* Exported machine-learning-ready datasets for downstream analytics.

---

## 🎓 Key Learnings

* SQL Querying
* Database Management
* SQLite Operations
* ETL Pipeline Development
* Feature Engineering
* Data Warehousing Concepts
* Data Quality Validation
* Machine Learning Data Preparation

---

## 🚀 Future Enhancements

* Customer Segmentation Analysis
* RFM Analysis
* Sales Forecasting Model
* Customer Churn Prediction
* Streamlit Dashboard
* PostgreSQL Integration
* Cloud Deployment

---

## 👨‍💻 Author

**Aanchal Dwivedi**

Aspiring Data Analyst | SQL Enthusiast | Python Developer | Machine Learning Learner

⭐ If you found this project useful, consider giving it a star!
