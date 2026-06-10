import sqlite3
import pandas as pd

print("Starting Script...")

conn = sqlite3.connect("database/warehouse.db")

query = """
SELECT
    customer_name,
    COUNT(*) AS total_orders,
    SUM(sales) AS total_sales,
    AVG(sales) AS avg_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC;
"""

df = pd.read_sql_query(query, conn)

print("Rows Found:", len(df))
print(df)

conn.close()

print("Finished Successfully!")