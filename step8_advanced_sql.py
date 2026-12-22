
import pandas as pd
import sqlite3

# Connect to the database
conn = sqlite3.connect("sales.db")

# Function to execute SQL queries
def run_query(title, query):
    print("\n===", title, "===")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

# 1. Create a separate category table
conn.execute("""
CREATE TABLE IF NOT EXISTS categories AS
SELECT DISTINCT category FROM sales;
""")

conn.commit()

# 2. INNER JOIN
run_query("INNER JOIN - Sales and Categories", """
SELECT s.order_id, s.product_name,
       c.category, s.total_price
FROM sales AS s
INNER JOIN categories AS c
ON s.category = c.category
LIMIT 10;
""")

# 3. Subquery
run_query("SUBQUERY - Orders Above Average Value", """
SELECT order_id, customer_name, total_price
FROM sales
WHERE total_price > (
    SELECT AVG(total_price) FROM sales
)
ORDER BY total_price DESC
LIMIT 10;
""")

# 4. CASE Statement
run_query("CASE - Order Value Classification", """
SELECT order_id, customer_name, total_price,
CASE
    WHEN total_price >= 20000 THEN 'High'
    WHEN total_price >= 10000 THEN 'Medium'
    ELSE 'Low'
END AS order_type
FROM sales
LIMIT 10;
""")

# 5. Count orders by classification
run_query("Order Classification Summary", """
SELECT
CASE
    WHEN total_price >= 20000 THEN 'High'
    WHEN total_price >= 10000 THEN 'Medium'
    ELSE 'Low'
END AS order_type,
COUNT(*) AS total_orders
FROM sales
GROUP BY order_type;
""")

# Close database connection
conn.close()

print("\nAdvanced SQL analysis completed successfully!")
