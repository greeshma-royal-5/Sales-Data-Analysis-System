
import sqlite3

# Connect to database
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# Create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    product_name TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Insert sample data only if table is empty
cursor.execute("SELECT COUNT(*) FROM sales")

if cursor.fetchone()[0] == 0:
    sales_data = [
        ("Rahul", "Laptop", 2, 45000),
        ("Priya", "Mobile", 3, 15000),
        ("Arjun", "Headphones", 5, 2000),
        ("Sneha", "Keyboard", 4, 1200),
        ("Kiran", "Monitor", 2, 12000)
    ]

    cursor.executemany("""
    INSERT INTO sales
    (customer_name, product_name, quantity, price)
    VALUES (?, ?, ?, ?)
    """, sales_data)

    conn.commit()

# Main menu
while True:

    print("\n================================")
    print("      SALES MANAGEMENT SYSTEM")
    print("================================")
    print("1. View All Sales Records")
    print("2. Calculate Total Revenue")
    print("3. Find Best-Selling Product")
    print("4. Product-wise Revenue")
    print("5. Search Customer")
    print("6. Sales Summary")
    print("7. Add New Sales Record")
    print("8. View Sales Chart")
    print("9. Exit")

    choice = input("\nEnter your choice: ")
    if choice == "1":

        cursor.execute("SELECT * FROM sales")
        records = cursor.fetchall()

        print("\n" + "=" * 85)
        print("                         ALL SALES RECORDS")
        print("=" * 85)

        print(f"{'ID':<8}{'Customer':<18}{'Product':<18}{'Quantity':<12}{'Price':<12}{'Total':<12}")
        print("-" * 85)

        for record in records:
            sale_id, customer, product, quantity, price = record
            total = quantity * price

            print(f"{sale_id:<8}{customer:<18}{product:<18}{quantity:<12}{price:<12.2f}{total:<12.2f}")

        print("=" * 85)

    elif choice == "2":

        cursor.execute("""
        SELECT SUM(quantity * price) FROM sales
        """)

        revenue = cursor.fetchone()[0]
        print("\nTotal Revenue: Rs.", revenue)

    elif choice == "3":

        cursor.execute("""
        SELECT product_name, SUM(quantity)
        FROM sales
        GROUP BY product_name
        ORDER BY SUM(quantity) DESC
        LIMIT 1
        """)

        result = cursor.fetchone()

        print("\nBest-Selling Product:", result[0])
        print("Quantity Sold:", result[1])

    elif choice == "4":

        cursor.execute("""
        SELECT product_name, SUM(quantity * price)
        FROM sales
        GROUP BY product_name
        ORDER BY SUM(quantity * price) DESC
        """)

        print("\nPRODUCT-WISE REVENUE")

        for product in cursor.fetchall():
            print(product[0], ": Rs.", product[1])

    elif choice == "5":

        customer = input("\nEnter customer name: ")

        cursor.execute("""
        SELECT * FROM sales
        WHERE customer_name COLLATE NOCASE = ?
        """, (customer,))

        results = cursor.fetchall()

        if results:
            print("\nCUSTOMER PURCHASE DETAILS")

            for record in results:
                print(record)
        else:
            print("Customer not found!")

    elif choice == "6":

        cursor.execute("SELECT COUNT(*) FROM sales")
        total_orders = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(quantity) FROM sales")
        total_items = cursor.fetchone()[0]

        cursor.execute("""
        SELECT COUNT(DISTINCT customer_name) FROM sales
        """)
        total_customers = cursor.fetchone()[0]

        cursor.execute("""
        SELECT SUM(quantity * price) FROM sales
        """)
        total_revenue = cursor.fetchone()[0]

        print("\n========== SALES SUMMARY ==========")
        print("Total Sales Records:", total_orders)
        print("Total Items Sold:", total_items)
        print("Total Customers:", total_customers)
        print("Total Revenue: Rs.", total_revenue)
        print("===================================")
    elif choice == "7":

        customer = input("Enter customer name: ").strip()
        product = input("Enter product name: ").strip()

        if not customer or not product:
            print("\nCustomer name and product name cannot be empty!")

        else:
            try:
                quantity = int(input("Enter quantity: "))
                price = float(input("Enter price: "))

                if quantity <= 0 or price <= 0:
                    print("\nQuantity and price must be greater than zero!")

                else:
                    cursor.execute("""
                    INSERT INTO sales
                    (customer_name, product_name, quantity, price)
                    VALUES (?, ?, ?, ?)
                    """, (customer, product, quantity, price))

                    conn.commit()

                    print("\nNew Sales Record Added Successfully!")

            except ValueError:
                print("\nInvalid input! Enter numbers for quantity and price.")
    
    elif choice == "8":

        import subprocess
        subprocess.run(["python", "sales_chart.py"])

    elif choice == "9":

        print("\nThank you for using Sales Management System!")
        break

    else:
        print("\nInvalid choice! Please enter 1 to 9.")

conn.close()