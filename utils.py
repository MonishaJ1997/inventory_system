from tkinter import messagebox
import pandas as pd

def check_low_stock(cursor):
    cursor.execute("SELECT item_name, quantity, min_quantity FROM stock WHERE quantity <= min_quantity")
    low_stock_items = cursor.fetchall()
    if low_stock_items:
        msg = "Low Stock Alert:\n" + "\n".join([f"{item[0]}: {item[1]}" for item in low_stock_items])
        messagebox.showwarning("Low Stock", msg)

def export_stock_excel(cursor):
    cursor.execute("SELECT * FROM stock")
    data = cursor.fetchall()
    df = pd.DataFrame(data, columns=["ID", "Item Name", "Quantity", "Min Quantity", "Supplier ID"])
    df.to_excel("stock_report.xlsx", index=False)
    messagebox.showinfo("Export Success", "Stock report exported to stock_report.xlsx")

def export_orders_excel(cursor):
    cursor.execute("SELECT * FROM purchase_orders")
    data = cursor.fetchall()
    df = pd.DataFrame(data, columns=["ID", "Stock ID", "Quantity", "Date"])
    df.to_excel("orders_report.xlsx", index=False)
    messagebox.showinfo("Export Success", "Purchase orders exported to orders_report.xlsx")
