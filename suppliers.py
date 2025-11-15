import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db

conn, cursor = connect_db()

def suppliers_window():
    win = tk.Toplevel()
    win.title("Supplier Management")
    win.geometry("600x350")

    def refresh_tree():
        for i in tree.get_children():
            tree.delete(i)
        cursor.execute("SELECT * FROM suppliers")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

    def add_supplier():
        name = entry_name.get()
        contact = entry_contact.get()
        if not name or not contact:
            messagebox.showerror("Error", "All fields required")
            return
        cursor.execute("INSERT INTO suppliers (name, contact) VALUES (?,?)", (name, contact))
        conn.commit()
        refresh_tree()

    def delete_supplier():
        selected = tree.selection()
        if not selected:
            return
        item = tree.item(selected)["values"][0]
        cursor.execute("DELETE FROM suppliers WHERE id=?", (item,))
        conn.commit()
        refresh_tree()

    tk.Label(win, text="Supplier Name").grid(row=0, column=0)
    tk.Label(win, text="Contact").grid(row=1, column=0)

    entry_name = tk.Entry(win)
    entry_contact = tk.Entry(win)
    entry_name.grid(row=0, column=1)
    entry_contact.grid(row=1, column=1)

    tk.Button(win, text="Add Supplier", command=add_supplier).grid(row=2, column=0, columnspan=2)
    tk.Button(win, text="Delete Selected", command=delete_supplier).grid(row=3, column=0, columnspan=2)

    tree = ttk.Treeview(win, columns=("ID","Name","Contact"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Contact", text="Contact")
    tree.grid(row=4, column=0, columnspan=2, sticky="nsew")

    refresh_tree()
