import psycopg2
from datetime import datetime

# Database connection parameters
db_params = {
    "host": "127.0.0.1",
    "database": "postgres",
    "user": "postgres",
    "password": "Your_password"
}

try:
    # Establishing the connection to the database
    conn = psycopg2.connect(**db_params)
    cur = conn.cursor()

    # Fetching data from the 'products' table
    cur.execute("SELECT name, stock, minimum, price FROM products")
    rows = cur.fetchall()

    # Display current date and time
    print(f"Date & Time: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("Products to order:\n")

    total_cost = 0

    # Calculating orders based on stock levels
    for row in rows:
        name, stock, minimum, price = row
        if stock < minimum:
            order_amount = minimum - stock
            cost = order_amount * float(price)
            total_cost += cost
            print(f"{name}: order {order_amount} units × £{price} = £{cost:.2f}")

    # Final result
    print(f"\nTotal cost: £{total_cost:.2f}")

    # Closing the database connection
    cur.close()
    conn.close()

except Exception as e:
    print(f"Database error: {e}")