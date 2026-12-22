
import pandas as pd

# Load the dataset
df = pd.read_csv("sales_data.csv")

# Display original dataset shape
print("=== Original Dataset Shape ===")
print(df.shape)

# Check missing values
print("\n=== Missing Values Before Cleaning ===")
print(df.isnull().sum())

# Check duplicate records
print("\n=== Duplicate Rows Before Cleaning ===")
print(df.duplicated().sum())

# Remove missing values
df = df.dropna()

# Remove duplicate records
df = df.drop_duplicates()

# Check missing values after cleaning
print("\n=== Missing Values After Cleaning ===")
print(df.isnull().sum())

# Check duplicates after cleaning
print("\n=== Duplicate Rows After Cleaning ===")
print(df.duplicated().sum())

# Display cleaned dataset shape
print("\n=== Cleaned Dataset Shape ===")
print(df.shape)

# Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nData cleaning completed successfully!")
