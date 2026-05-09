from db import get_connection

def add_customer(name, phone, email, address):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO customers (name, phone, email, address)
        VALUES (%s, %s, %s, %s)
    """, (name, phone, email, address))

    conn.commit()
    conn.close()

def view_customers():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")
    for row in cursor.fetchall():
        print(row)

    conn.close()