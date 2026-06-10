import sqlite3
import pandas as pd

conn = sqlite3.connect("database/warehouse.db")

with open("sql/analytics.sql", "r") as file:
    query = file.read()

df = pd.read_sql_query(query, conn)

print(df)

conn.close()