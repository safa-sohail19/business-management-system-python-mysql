from customers import add_customer, view_customers
from products import add_product, view_products
from orders import place_order
from reports import (
    export_customers_to_excel,
    export_products_to_excel,
    export_orders_to_excel,
    export_payments_to_excel
)

while True:
    print("\n===== BUSINESS SYSTEM =====")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Add Product")
    print("4. View Products")
    print("5. Place Order")1
    print("6. Export Customers Report")
    print("7. Export Products Report")
    print("8. Export Orders Report")
    print("9. Export Payments Report")
    print("10. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        address = input("Address: ")
        add_customer(name, phone, email, address)

    elif choice == "2":
        view_customers()

    elif choice == "3":
        name = input("Product name: ")
        price = float(input("Price: "))
        stock = int(input("Stock: "))
        add_product(name, price, stock)

    elif choice == "4":
        view_products()

    elif choice == "5":
        place_order()

    elif choice == "6":
        export_customers_to_excel()

    elif choice == "7":
        export_products_to_excel()

    elif choice == "8":
        export_orders_to_excel()

    elif choice == "9":
        export_payments_to_excel()

    elif choice == "10":
        print("Exit")
        break
