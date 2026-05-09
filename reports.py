from db import get_connection
from openpyxl import Workbook

def export_customers_to_excel():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()

    wb = Workbook()
    ws = wb.active

    ws.title = "Customers Report"

    headers = ["Customer ID", "Name", "Phone", "Email", "Address"]
    ws.append(headers)

    for customer in customers:
        ws.append(customer)

    wb.save("excel_reports/customers_report.xlsx")

    conn.close()

    print("Excel report exported successfully")
def export_products_to_excel():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    wb = Workbook()
    ws = wb.active

    ws.title = "Products Report"

    headers = ["Product ID", "Name", "Price", "Stock"]
    ws.append(headers)

    for product in products:
        ws.append(product)

    wb.save("excel_reports/products_report.xlsx")

    conn.close()

    print("Products report exported successfully")

def export_orders_to_excel():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            o.order_id,
            c.name,
            p.name,
            oi.quantity,
            oi.subtotal
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN products p ON oi.product_id = p.product_id
    """)

    orders = cursor.fetchall()

    wb = Workbook()
    ws = wb.active

    ws.title = "Orders Report"

    headers = [
        "Order ID",
        "Customer Name",
        "Product Name",
        "Quantity",
        "Subtotal"
    ]

    ws.append(headers)

    for order in orders:
        ws.append(order)

    wb.save("excel_reports/orders_report.xlsx")

    conn.close()

    print("Orders report exported successfully")

def export_payments_to_excel():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            payment_id,
            order_id,
            amount,
            method,
            status
        FROM payments
    """)

    payments = cursor.fetchall()

    wb = Workbook()
    ws = wb.active

    ws.title = "Payments Report"

    headers = [
        "Payment ID",
        "Order ID",
        "Amount",
        "Method",
        "Status"
    ]

    ws.append(headers)

    for payment in payments:
        ws.append(payment)

    wb.save("excel_reports/payments_report.xlsx")

    conn.close()

    print("Payments report exported successfully")