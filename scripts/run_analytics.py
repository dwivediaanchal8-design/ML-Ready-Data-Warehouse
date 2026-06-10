import sqlite3
import pandas as pd

conn = sqlite3.connect("database/warehouse.db")

with open("sql/analytics.sql") as f:
    query = f.read()

result = pd.read_sql_query(query, conn)

print(result)

conn.close()