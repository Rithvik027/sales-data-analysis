import pandas as pd

# Step 1: Load data
df = pd.read_csv("sales_data.csv")

# Step 2: Clean column names
df.columns = df.columns.str.strip()

# Step 3: Convert Quantity & Price to numeric
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# Step 4: Handle missing values
df['Quantity'] = df['Quantity'].fillna(0)
df['Price'] = df['Price'].fillna(0)

# Step 5: Remove duplicate rows
df = df.drop_duplicates()

# Step 6: Create Total_Sales column
df['Total_Sales'] = df['Quantity'] * df['Price']

# Step 7: Metrics (Sales & Quantity)
total_quantity = df['Quantity'].sum()
total_sales = df['Total_Sales'].sum()
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Step 8: Print report
print(" SALES ANALYSIS REPORT")
print("------------------------")
print(f"Total Quantity Sold : {int(total_quantity)}")
print(f"Total Sales         : ₹{total_sales:,.2f}")
print(f"Best-Selling Product: {best_product}")
