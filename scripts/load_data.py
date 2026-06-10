import pandas as pd
import sqlite3

# Read CSV file
df = pd.read_csv("data/sales_data.csv")

# Connect to SQLite database
conn = sqlite3.connect("database/warehouse.db")

# Load data into database table
df.to_sql(
    name="sales",
    con=conn,
    if_exists="replace",
    index=False
)

# Close connection
conn.close()

print("Data loaded successfully!")