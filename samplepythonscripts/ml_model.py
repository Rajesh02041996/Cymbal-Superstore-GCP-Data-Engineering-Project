import pandas as pd
from sklearn.linear_model import LinearRegression

# Load transformed data
data = pd.read_csv("../data/transformed_data.csv")

# Train simple revenue prediction model
X = data[["quantity", "price"]]
y = data["total_revenue"]

model = LinearRegression()
model.fit(X, y)

print("Model trained successfully!")
print("Coefficients:", model.coef_)
