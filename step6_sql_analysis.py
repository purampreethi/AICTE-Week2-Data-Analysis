
import pandas as pd
import sqlite3

# Load the cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Create SQL database
conn = sqlite3.connect("sales.db")

# Create sales table
df.to_sql("sales", conn, if_exists="replace", index=False)

print("SQL Database created successfully!")

# Display first 5 records using SQL
query = "SELECT * FROM sales LIMIT 5"

result = pd.read_sql_query(query, conn)

print("\n=== First 5 Records Using SQL ===")
print(result.to_string(index=False))

# Count total records
query = "SELECT COUNT(*) AS total_records FROM sales"

print("\n=== Total Records ===")
print(pd.read_sql_query(query, conn))

# Close database connection
conn.close()
