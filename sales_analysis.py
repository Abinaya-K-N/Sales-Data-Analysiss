import pandas as pd

# Step 1: Load data
df = pd.read_csv("sales_data (1).csv")
print("Data Loaded Successfully")
print(df.head())

# Step 2: Explore data
print("\nShape of data:", df.shape)
print("\nColumns:", df.columns)
print("\nData types:")
print(df.info())

# Step 3: Clean data
df = df.drop_duplicates()

# Step 4: Analysis (Financial Metrics)
total_revenue = df['Total_Sales'].sum()
average_sale = df['Total_Sales'].mean()
highest_sale = df['Total_Sales'].max()
best_product = df.groupby('Product')['Quantity'].sum().idxmax()

# Step 5: Report
print("\n------ SALES REPORT ------")
print("Total Revenue:", total_revenue)
print("Average Sale:", round(average_sale, 2))
print("Highest Sale:", highest_sale)
print("Best Selling Product:", best_product)
print("---------------------------")
