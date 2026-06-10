import sqlite3
import pandas as pd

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

ml_dataset = pd.read_sql_query(query, conn)

ml_dataset.to_csv(
    "output/ml_dataset.csv",
    index=False
)

conn.close()

print("ML Dataset Exported Successfully!")
print("\nPreview:")
print(ml_dataset.head())