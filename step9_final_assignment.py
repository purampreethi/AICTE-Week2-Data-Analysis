
import pandas as pd
import sqlite3

# Connect to the database
conn = sqlite3.connect("sales.db")

# Function to execute queries and save results
def run_query(title, query, filename):
    print("\n===", title, "===")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))
    result.to_csv(filename, index=False)

# 1. Top 5 customers by total spending
run_query("Top 5 Customers", """
SELECT customer_name,
       COUNT(*) AS total_orders,
       SUM(total_price) AS total_spending
FROM sales
GROUP BY customer_name
ORDER BY total_spending DESC
LIMIT 5;
""", "top_customers.csv")

# 2. Overall average order value
run_query("Average Order Value", """
SELECT COUNT(*) AS total_orders,
       SUM(total_price) AS total_revenue,
       ROUND(AVG(total_price), 2) AS average_order_value
FROM sales;
""", "average_order_value.csv")

# 3. Category-wise average order value
run_query("Category-wise Average Order Value", """
SELECT category,
       COUNT(*) AS total_orders,
       ROUND(AVG(total_price), 2) AS average_order_value
FROM sales
GROUP BY category
ORDER BY average_order_value DESC;
""", "category_average.csv")

# 4. Region-wise revenue
run_query("Region-wise Revenue", """
SELECT region,
       COUNT(*) AS total_orders,
       SUM(total_price) AS total_revenue
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;
""", "region_revenue.csv")

# 5. Monthly sales analysis
run_query("Monthly Sales Analysis", """
SELECT strftime('%Y-%m', order_date) AS month,
       COUNT(*) AS total_orders,
       SUM(total_price) AS total_revenue
FROM sales
GROUP BY month
ORDER BY month;
""", "monthly_sales.csv")

# Close database connection
conn.close()

print("\nFinal SQL assignment completed successfully!")
