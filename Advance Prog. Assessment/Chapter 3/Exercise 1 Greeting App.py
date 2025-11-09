import tkinter as tk
from tkinter import ttk

def update_greeting():
    name = name_entry.get()
    color = color_var.get()
    if name:
        greeting_label.config(text=f"Hello, {name}!", fg=color)
    else:
        greeting_label.config(text="Please enter your name!", fg="black")

root = tk.Tk()
root.title("Greeting App")
root.geometry("300x200")

input_frame = tk.Frame(root, bg="#d0e1ff")
input_frame.pack(fill="both", expand=True)

display_frame = tk.Frame(root, bg="#fff3cd")
display_frame.pack(fill="both", expand=True)

title_label = tk.Label(input_frame, text="Enter Your Details", fg="blue", bg="#d0e1ff", font=("Arial", 12, "bold"))
title_label.pack(pady=5)

name_entry = tk.Entry(input_frame, width=25)
name_entry.pack(pady=5)

color_var = tk.StringVar(value="black")
color_menu = ttk.Combobox(input_frame, textvariable=color_var, values=["red", "green", "blue", "purple", "black"], state="readonly")
color_menu.pack(pady=5)

update_button = tk.Button(input_frame, text="Update Greeting", command=update_greeting)
update_button.pack(pady=5)

greeting_label = tk.Label(display_frame, text="", bg="#fff3cd", font=("Arial", 12))
greeting_label.pack(pady=15)

root.mainloop()
