
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Select numerical columns
numerical_data = df[["quantity", "unit_price", "total_price"]]

# Display numerical data
print("=== Numerical Columns ===")
print(numerical_data.head())

# Create correlation matrix
correlation_matrix = numerical_data.corr()

# Display correlation matrix
print("\n=== Correlation Matrix ===")
print(correlation_matrix.round(3))

# Save correlation matrix
correlation_matrix.to_csv("correlation_matrix.csv")

print("\nCorrelation analysis completed successfully!")
