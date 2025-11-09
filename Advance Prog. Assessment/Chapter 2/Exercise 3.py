import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Login Page")
root.geometry("400x300")
root.config(bg="white")

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=2)

title_label = tk.Label(root, text="Login", font=("Arial", 24, "bold"), bg="white", fg="#2c3e50")
title_label.grid(row=0, column=0, columnspan=2, pady=30)

username_label = tk.Label(root, text="Username:", font=("Arial", 12), bg="white", fg="#2c3e50")
username_label.grid(row=1, column=0, padx=20, pady=10, sticky="e")

username_entry = tk.Entry(root, font=("Arial", 12), width=25)
username_entry.grid(row=1, column=1, padx=20, pady=10, sticky="w")

password_label = tk.Label(root, text="Password:", font=("Arial", 12), bg="white", fg="#2c3e50")
password_label.grid(row=2, column=0, padx=20, pady=10, sticky="e")

password_entry = tk.Entry(root, font=("Arial", 12), width=25, show="*")
password_entry.grid(row=2, column=1, padx=20, pady=10, sticky="w")

def login():
    username = username_entry.get()
    password = password_entry.get()
    
    if username == "" or password == "":
        messagebox.showwarning("Input Error", "Please enter both username and password")
    else:
        messagebox.showinfo("Login", f"Welcome, {username}!")
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

login_button = tk.Button(root, text="Login", font=("Arial", 12, "bold"), 
                         bg="#3498db", fg="white", width=15, command=login)
login_button.grid(row=3, column=0, columnspan=2, pady=30)

root.mainloop()