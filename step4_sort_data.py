
import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Sort by category and total price
sorted_data = df.sort_values(
    by=["category", "total_price"],
    ascending=[True, False]
)

# Display first 10 sorted records
print("=== Sorted Sales Data ===")
print(sorted_data.head(10).to_string(index=False))

# Save the sorted dataset
sorted_data.to_csv("sorted_sales_data.csv", index=False)

print("\nSorting completed successfully!")
