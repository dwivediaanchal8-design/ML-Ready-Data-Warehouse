import sqlite3
import pandas as pd

conn = sqlite3.connect("database/warehouse.db")

df = pd.read_sql_query("SELECT * FROM sales", conn)

print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

conn.close()