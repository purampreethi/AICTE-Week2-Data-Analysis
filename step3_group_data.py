
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Group data by category and calculate revenue
category_revenue = df.groupby("category")["total_price"].sum()

# Display category-wise revenue
print("=== Category-wise Total Revenue ===")
print(category_revenue)

# Calculate overall revenue
total_revenue = df["total_price"].sum()

print("\n=== Overall Total Revenue ===")
print(total_revenue)

# Find highest revenue category
print("\n=== Highest Revenue Category ===")
print(category_revenue.idxmax())

# Find lowest revenue category
print("\n=== Lowest Revenue Category ===")
print(category_revenue.idxmin())

# Save the result
category_revenue.to_csv("category_revenue.csv")

print("\nRevenue analysis completed successfully!")
