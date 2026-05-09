from db import get_connection

def add_product(name, price, stock):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products (name, price, stock)
        VALUES (%s, %s, %s)
    """, (name, price, stock))

    conn.commit()
    conn.close()

def view_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    for row in cursor.fetchall():
        print(row)

    conn.close()