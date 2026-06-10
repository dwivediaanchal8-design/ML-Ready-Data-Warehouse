import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("database/warehouse.db")

query = """
SELECT
    customer_id,
    customer_name,
    COUNT(*) AS total_orders,
    SUM(sales) AS total_sales,
    AVG(sales) AS avg_sales,
    MAX(sales) AS max_sale,
    MIN(sales) AS min_sale
FROM sales
GROUP BY customer_id, customer_name;
"""

features_df = pd.read_sql_query(query, conn)

print(features_df)

conn.close()