import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db
from datetime import datetime

conn, cursor = connect_db()

def orders_window():
    win = tk.Toplevel()
    win.title("Purchase Orders")
    win.geometry("600x400")

    def refresh_tree():
        for i in tree.get_children():
            tree.delete(i)
        cursor.execute("SELECT * FROM purchase_orders")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    def add_order():
        stock_id = entry_stock.get()
        qty = entry_qty.get()
        if not stock_id or not qty:
            messagebox.showerror("Error", "All fields required")
            return
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("INSERT INTO purchase_orders (stock_id, quantity, date) VALUES (?,?,?)",
                       (int(stock_id), int(qty), date))
        # Update stock quantity
        cursor.execute("UPDATE stock SET quantity = quantity + ? WHERE id=?", (int(qty), int(stock_id)))
        conn.commit()
        refresh_tree()

    tk.Label(win, text="Stock ID").grid(row=0, column=0)
    tk.Label(win, text="Quantity").grid(row=1, column=0)
    entry_stock = tk.Entry(win)
    entry_qty = tk.Entry(win)
    entry_stock.grid(row=0, column=1)
    entry_qty.grid(row=1, column=1)

    tk.Button(win, text="Add Order", command=add_order).grid(row=2, column=0, columnspan=2)

    tree = ttk.Treeview(win, columns=("ID","Stock ID","Quantity","Date"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Stock ID", text="Stock ID")
    tree.heading("Quantity", text="Quantity")
    tree.heading("Date", text="Date")
    tree.grid(row=3, column=0, columnspan=2, sticky="nsew")

    refresh_tree()
