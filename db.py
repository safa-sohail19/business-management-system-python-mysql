import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # XAMPP default is empty
        database="business_system"
    )
    return conn
