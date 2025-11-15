import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db

conn, cursor = connect_db()

def stock_window():
    win = tk.Toplevel()
    win.title("Stock Management")
    win.geometry("700x400")

    def refresh_tree():
        for i in tree.get_children():
            tree.delete(i)
        cursor.execute("SELECT * FROM stock")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    def add_stock():
        name = entry_name.get()
        qty = entry_qty.get()
        min_qty = entry_min.get()
        supplier = entry_supplier.get()
        if not name or not qty or not min_qty:
            messagebox.showerror("Error", "All fields required")
            return
        cursor.execute("INSERT INTO stock (item_name, quantity, min_quantity, supplier_id) VALUES (?,?,?,?)",
                       (name, int(qty), int(min_qty), int(supplier) if supplier else None))
        conn.commit()
        refresh_tree()

    def delete_stock():
        selected = tree.selection()
        if not selected:
            return
        item = tree.item(selected)["values"][0]
        cursor.execute("DELETE FROM stock WHERE id=?", (item,))
        conn.commit()
        refresh_tree()

    # Form
    tk.Label(win, text="Item Name").grid(row=0, column=0)
    tk.Label(win, text="Quantity").grid(row=1, column=0)
    tk.Label(win, text="Min Quantity").grid(row=2, column=0)
    tk.Label(win, text="Supplier ID").grid(row=3, column=0)

    entry_name = tk.Entry(win)
    entry_qty = tk.Entry(win)
    entry_min = tk.Entry(win)
    entry_supplier = tk.Entry(win)

    entry_name.grid(row=0, column=1)
    entry_qty.grid(row=1, column=1)
    entry_min.grid(row=2, column=1)
    entry_supplier.grid(row=3, column=1)

    tk.Button(win, text="Add Stock", command=add_stock).grid(row=4, column=0, columnspan=2)
    tk.Button(win, text="Delete Selected", command=delete_stock).grid(row=5, column=0, columnspan=2)

    # Treeview
    tree = ttk.Treeview(win, columns=("ID","Item","Qty","Min Qty","Supplier"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Item", text="Item Name")
    tree.heading("Qty", text="Quantity")
    tree.heading("Min Qty", text="Min Quantity")
    tree.heading("Supplier", text="Supplier ID")
    tree.grid(row=6, column=0, columnspan=2, sticky="nsew")
    
    refresh_tree()
