
import pandas as pd

# Load CSV file
df = pd.read_csv("sales_data.csv")

# Display first 5 rows
print("=== First 5 Rows ===")
print(df.head())

# Display dataset shape
print("\n=== Dataset Shape ===")
print(df.shape)

# Display basic information
print("\n=== Basic Info ===")
df.info()

# Display summary statistics
print("\n=== Summary Statistics ===")
print(df.describe())
