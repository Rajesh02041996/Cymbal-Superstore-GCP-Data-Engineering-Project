import time
import random

# Simulate streaming events
products = ["P001", "P002", "P003"]
customers = ["C001", "C002", "C003"]

for i in range(10):
    event = {
        "order_id": 2000 + i,
        "customer_id": random.choice(customers),
        "product_id": random.choice(products),
        "quantity": random.randint(1, 5),
        "price": random.randint(200, 1200),
        "timestamp": time.time()
    }
    print("Streaming event:", event)
    time.sleep(1)
