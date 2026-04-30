import pandas as pd

# Load sample data
sales = pd.read_csv("../data/sales_data.csv")
customers = pd.read_csv("../data/customers.csv")
inventory = pd.read_csv("../data/inventory.csv")

# Join sales with customers and inventory
etl_data = sales.merge(customers, on="customer_id").merge(inventory, on="product_id")

# Transform: calculate total revenue
etl_data["total_revenue"] = etl_data["quantity"] * etl_data["price"]

# Save transformed data
etl_data.to_csv("../data/transformed_data.csv", index=False)

print("ETL pipeline executed successfully!")
