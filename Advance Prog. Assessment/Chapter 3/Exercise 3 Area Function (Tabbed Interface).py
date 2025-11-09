import tkinter as tk
from tkinter import ttk
import math

def calc_circle():
    r = float(radius_entry.get())
    area = math.pi * r * r
    circle_result.config(text=f"Area: {area:.2f}")

def calc_square():
    s = float(side_entry.get())
    area = s * s
    square_result.config(text=f"Area: {area:.2f}")

def calc_rectangle():
    l = float(length_entry.get())
    w = float(width_entry.get())
    area = l * w
    rect_result.config(text=f"Area: {area:.2f}")

root = tk.Tk()
root.title("Area Calculator")
root.geometry("300x250")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

circle_tab = ttk.Frame(notebook)
notebook.add(circle_tab, text="Circle")
tk.Label(circle_tab, text="Radius:").pack(pady=5)
radius_entry = tk.Entry(circle_tab)
radius_entry.pack()
tk.Button(circle_tab, text="Calculate", command=calc_circle).pack(pady=5)
circle_result = tk.Label(circle_tab, text="")
circle_result.pack()

square_tab = ttk.Frame(notebook)
notebook.add(square_tab, text="Square")
tk.Label(square_tab, text="Side Length:").pack(pady=5)
side_entry = tk.Entry(square_tab)
side_entry.pack()
tk.Button(square_tab, text="Calculate", command=calc_square).pack(pady=5)
square_result = tk.Label(square_tab, text="")
square_result.pack()

rect_tab = ttk.Frame(notebook)
notebook.add(rect_tab, text="Rectangle")
tk.Label(rect_tab, text="Length:").pack(pady=5)
length_entry = tk.Entry(rect_tab)
length_entry.pack()
tk.Label(rect_tab, text="Width:").pack(pady=5)
width_entry = tk.Entry(rect_tab)
width_entry.pack()
tk.Button(rect_tab, text="Calculate", command=calc_rectangle).pack(pady=5)
rect_result = tk.Label(rect_tab, text="")
rect_result.pack()

root.mainloop()
