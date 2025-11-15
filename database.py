import sqlite3

def connect_db():
    conn = sqlite3.connect("inventory.db")
    cursor = conn.cursor()

    # Stock table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT,
            quantity INTEGER,
            min_quantity INTEGER,
            supplier_id INTEGER
        )
    """)

    # Suppliers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS suppliers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            contact TEXT
        )
    """)

    # Purchase Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS purchase_orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_id INTEGER,
            quantity INTEGER,
            date TEXT
        )
    """)

    conn.commit()
    return conn, cursor
