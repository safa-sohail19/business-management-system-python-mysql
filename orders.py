from db import get_connection

def create_order(customer_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO orders (customer_id) VALUES (%s)", (customer_id,))
    conn.commit()

    order_id = cursor.lastrowid
    conn.close()

    return order_id


def add_order_item(order_id, product_id, quantity):
    conn = get_connection()
    cursor = conn.cursor()

    # check stock
    cursor.execute("SELECT stock, price FROM products WHERE product_id = %s", (product_id,))
    result = cursor.fetchone()

    stock = result[0]
    price = result[1]

    if quantity > stock:
        print("Not enough stock")
        conn.close()
        return

    subtotal = price * quantity

    cursor.execute("""
        INSERT INTO order_items (order_id, product_id, quantity, subtotal)
        VALUES (%s, %s, %s, %s)
    """, (order_id, product_id, quantity, subtotal))

    # reduce stock
    cursor.execute("""
        UPDATE products SET stock = stock - %s WHERE product_id = %s
    """, (quantity, product_id))

    conn.commit()
    conn.close()


def view_order_summary(order_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.name, oi.quantity, oi.subtotal
        FROM order_items oi
        JOIN products p ON oi.product_id = p.product_id
        WHERE oi.order_id = %s
    """, (order_id,))

    total = 0

    print("\nORDER SUMMARY")
    for row in cursor.fetchall():
        print(row)
        total += row[2]

    print("TOTAL:", total)

    conn.close()
    return total


def place_order():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")
    print("\nCustomers:")
    for c in cursor.fetchall():
        print(c)

    customer_id = int(input("\nCustomer ID: "))
    order_id = create_order(customer_id)

    while True:
        cursor.execute("SELECT * FROM products")
        print("\nProducts:")
        for p in cursor.fetchall():
            print(p)

        product_id = int(input("Product ID: "))
        quantity = int(input("Quantity: "))

        add_order_item(order_id, product_id, quantity)

        more = input("Add more? (y/n): ")
        if more.lower() != "y":
            break

    conn.close()

    print("Order placed successfully")
    total = view_order_summary(order_id)

    method = input("Payment method: ")
    status = input("Payment status (Paid/Pending): ")

    add_payment(order_id, total, method, status)

def add_payment(order_id, amount, method, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO payments (order_id, amount, method, status)
        VALUES (%s, %s, %s, %s)
    """, (order_id, amount, method, status))

    conn.commit()
    conn.close()

    print("Payment added successfully")