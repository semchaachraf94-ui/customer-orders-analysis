"""Customer Orders Analysis - pandas project by Achraf Semcha.

Answers three questions with pandas (same ideas as SQL):
1. How many orders does each customer have? (JOIN + GROUP BY + COUNT)
2. What is the average age per city? (GROUP BY + AVG)
3. Who are the customers from Katowice? (WHERE)
"""
import pandas as pd

customers = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "name": ["Anna", "Omar", "Maria", "Jan"],
    "city": ["Katowice", "Warsaw", "Katowice", "Krakow"],
    "age": [28, 35, 42, 24],
})

orders = pd.DataFrame({
    "customer_id": [1, 1, 3],
    "product": ["Laptop", "Mouse", "Phone"],
})

# JOIN in pandas = merge (match the numbers)
merged = customers.merge(orders, left_on="id", right_on="customer_id")

# 1. Orders per customer
orders_per_customer = merged.groupby("name").size()
print("Orders per customer:")
print(orders_per_customer)

# 2. Average age per city
average_age = customers.groupby("city")["age"].mean()
print("\nAverage age per city:")
print(average_age)

# 3. Customers from Katowice
katowice_customers = customers[customers["city"] == "Katowice"]
print("\nCustomers from Katowice:")
print(katowice_customers)
