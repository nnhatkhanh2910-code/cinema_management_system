# ================================
# File: customers.py
# Customer Management
# ================================

from db_connection import get_connection
from tabulate import tabulate

def list_customers():
    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Customers")
    rows = cursor.fetchall()
    print("\n👤 CUSTOMER LIST:")
    print(tabulate(rows,
        headers=["ID", "Customer Name", "Phone Number"],
        tablefmt="grid"))
    cursor.close()
    conn.close()

def add_customer():
    print("\n➕ ADD NEW CUSTOMER")
    name  = input("Customer name: ")
    phone = input("Phone number: ")

    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Customers (CustomerName, PhoneNumber) VALUES (%s, %s)",
        (name, phone)
    )
    conn.commit()
    print(f"✅ Customer '{name}' added successfully!")
    cursor.close()
    conn.close()

def update_customer():
    list_customers()
    print("\n✏️ UPDATE CUSTOMER")
    cust_id = int(input("Enter CustomerID to update: "))
    name    = input("New name: ")
    phone   = input("New phone number: ")

    conn = get_connection()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute(
        """UPDATE Customers
           SET CustomerName=%s, PhoneNumber=%s
           WHERE CustomerID=%s""",
        (name, phone, cust_id)
    )
    conn.commit()
    print(f"✅ Customer ID {cust_id} updated successfully!")
    cursor.close()
    conn.close()