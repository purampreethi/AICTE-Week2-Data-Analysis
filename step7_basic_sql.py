
import pandas as pd
import sqlite3

# Connect to the existing database
conn = sqlite3.connect("sales.db")

# Function to execute SQL queries
def run_query(title, query):
    print("\n===", title, "===")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

# 1. SELECT
run_query("SELECT - First 5 Records", """
SELECT * FROM sales LIMIT 5;
""")

# 2. WHERE
run_query("WHERE - Electronics Orders", """
SELECT order_id, product_name, category, total_price
FROM sales
WHERE category = 'Electronics'
LIMIT 10;
""")

# 3. SUM
run_query("SUM - Total Revenue", """
SELECT SUM(total_price) AS total_revenue
FROM sales;
""")

# 4. AVG
run_query("AVG - Average Order Value", """
SELECT ROUND(AVG(total_price), 2) AS average_order_value
FROM sales;
""")

# 5. COUNT
run_query("COUNT - Total Orders", """
SELECT COUNT(*) AS total_orders
FROM sales;
""")

# 6. GROUP BY
run_query("GROUP BY - Category-wise Revenue", """
SELECT category, SUM(total_price) AS revenue
FROM sales
GROUP BY category;
""")

# 7. ORDER BY
run_query("ORDER BY - Top 5 Highest Value Orders", """
SELECT order_id, customer_name, category, total_price
FROM sales
ORDER BY total_price DESC
LIMIT 5;
""")

# Close database connection
conn.close()

print("\nBasic SQL analysis completed successfully!")
