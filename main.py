import tkinter as tk
from stock import stock_window
from suppliers import suppliers_window
from purchase_orders import orders_window
from utils import check_low_stock, export_stock_excel, export_orders_excel
from database import connect_db

conn, cursor = connect_db()

root = tk.Tk()
root.title("Inventory Management System")
root.geometry("400x400")

tk.Button(root, text="Manage Stock", width=25, command=stock_window).pack(pady=10)
tk.Button(root, text="Manage Suppliers", width=25, command=suppliers_window).pack(pady=10)
tk.Button(root, text="Purchase Orders", width=25, command=orders_window).pack(pady=10)
tk.Button(root, text="Check Low Stock", width=25, command=lambda: check_low_stock(cursor)).pack(pady=10)
tk.Button(root, text="Export Stock to Excel", width=25, command=lambda: export_stock_excel(cursor)).pack(pady=10)
tk.Button(root, text="Export Orders to Excel", width=25, command=lambda: export_orders_excel(cursor)).pack(pady=10)

root.mainloop()
