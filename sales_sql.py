import sqlite3
import matplotlib.pyplot as plt

# Connect to SQLite database (creates file if it doesn’t exist)
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Insert sample data only if table is empty
cursor.execute("SELECT COUNT(*) FROM sales")
if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO sales (product, quantity, price)
    VALUES (?, ?, ?)
    """, [
        ("Shoes", 10, 50.0),
        ("Shoes", 5, 50.0),
        ("T-shirt", 20, 15.0),
        ("Jeans", 8, 40.0),
        ("Hat", 15, 10.0)
    ])
    conn.commit()

# Total quantity sold
cursor.execute("SELECT SUM(quantity) FROM sales")
total_quantity = cursor.fetchone()[0]

# Total revenue
cursor.execute("SELECT SUM(quantity * price) FROM sales")
total_revenue = cursor.fetchone()[0]

print("📊 Total Quantity Sold:", total_quantity)
print("💰 Total Revenue:", total_revenue)

# Get sales by product for chart
cursor.execute("SELECT product, SUM(quantity*price) as revenue FROM sales GROUP BY product")
sales_data = cursor.fetchall()

conn.close()

# Unpack data for chart
products = [row[0] for row in sales_data]
revenues = [row[1] for row in sales_data]

# Create bar chart
plt.bar(products, revenues, color="skyblue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.title("Sales Revenue by Product")
plt.show()
