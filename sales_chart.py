import sqlite3
import matplotlib.pyplot as plt

# Connect to sales database
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Get product-wise revenue
cursor.execute("""
SELECT product_name, SUM(quantity * price)
FROM sales
GROUP BY product_name
ORDER BY SUM(quantity * price) DESC
""")

data = cursor.fetchall()

conn.close()

# Separate product names and revenue
products = [row[0] for row in data]
revenue = [row[1] for row in data]

# Create bar chart
plt.figure(figsize=(10, 6))

bars = plt.bar(products, revenue)

plt.title("Product-wise Sales Revenue", fontsize=16)
plt.xlabel("Products")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=20)
plt.grid(axis="y", linestyle="--", alpha=0.4)

# Display revenue on top of each bar
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"Rs. {height:,.0f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.show()