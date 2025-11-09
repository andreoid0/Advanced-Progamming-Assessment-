import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Arithmetic Calculator")
root.geometry("450x400")
root.config(bg="#ecf0f1")

title_label = tk.Label(root, text="Arithmetic Operations Calculator", 
                       font=("Arial", 18, "bold"), bg="#ecf0f1", fg="#2c3e50")
title_label.pack(pady=20)

input_frame = tk.Frame(root, bg="#ecf0f1")
input_frame.pack(pady=10)

tk.Label(input_frame, text="First Number:", font=("Arial", 12), 
         bg="#ecf0f1", fg="#2c3e50").grid(row=0, column=0, padx=10, pady=10, sticky="e")
num1_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief=tk.GROOVE)
num1_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(input_frame, text="Second Number:", font=("Arial", 12), 
         bg="#ecf0f1", fg="#2c3e50").grid(row=1, column=0, padx=10, pady=10, sticky="e")
num2_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief=tk.GROOVE)
num2_entry.grid(row=1, column=1, padx=10, pady=10)

result_label = tk.Label(root, text="Result: ", font=("Arial", 14, "bold"), 
                        bg="#ecf0f1", fg="#27ae60")
result_label.pack(pady=20)

def calculate(operation):
    try:
        num1 = float(num1_entry.get())
        num2 = float(num2_entry.get())
        
        if operation == "add":
            result = num1 + num2
            result_label.config(text=f"Result: {num1} + {num2} = {result}")
        elif operation == "subtract":
            result = num1 - num2
            result_label.config(text=f"Result: {num1} - {num2} = {result}")
        elif operation == "multiply":
            result = num1 * num2
            result_label.config(text=f"Result: {num1} × {num2} = {result}")
        elif operation == "divide":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return
            result = num1 / num2
            result_label.config(text=f"Result: {num1} ÷ {num2} = {result:.4f}")
        elif operation == "modulo":
            if num2 == 0:
                messagebox.showerror("Error", "Cannot perform modulo with zero!")
                return
            result = num1 % num2
            result_label.config(text=f"Result: {num1} % {num2} = {result}")
            
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

def clear_all():
    num1_entry.delete(0, tk.END)
    num2_entry.delete(0, tk.END)
    result_label.config(text="Result: ")

button_frame = tk.Frame(root, bg="#ecf0f1")
button_frame.pack(pady=20)

btn_add = tk.Button(button_frame, text="Addition (+)", font=("Arial", 11, "bold"), 
                    bg="#3498db", fg="white", width=12, height=2,
                    command=lambda: calculate("add"))
btn_add.grid(row=0, column=0, padx=5, pady=5)

btn_subtract = tk.Button(button_frame, text="Subtraction (-)", font=("Arial", 11, "bold"), 
                         bg="#9b59b6", fg="white", width=12, height=2,
                         command=lambda: calculate("subtract"))
btn_subtract.grid(row=0, column=1, padx=5, pady=5)

btn_multiply = tk.Button(button_frame, text="Multiplication (×)", font=("Arial", 11, "bold"), 
                         bg="#e67e22", fg="white", width=12, height=2,
                         command=lambda: calculate("multiply"))
btn_multiply.grid(row=0, column=2, padx=5, pady=5)

btn_divide = tk.Button(button_frame, text="Division (÷)", font=("Arial", 11, "bold"), 
                       bg="#e74c3c", fg="white", width=12, height=2,
                       command=lambda: calculate("divide"))
btn_divide.grid(row=1, column=0, padx=5, pady=5)

btn_modulo = tk.Button(button_frame, text="Modulo (%)", font=("Arial", 11, "bold"), 
                       bg="#16a085", fg="white", width=12, height=2,
                       command=lambda: calculate("modulo"))
btn_modulo.grid(row=1, column=1, padx=5, pady=5)

btn_clear = tk.Button(button_frame, text="Clear", font=("Arial", 11, "bold"), 
                      bg="#95a5a6", fg="white", width=12, height=2,
                      command=clear_all)
btn_clear.grid(row=1, column=2, padx=5, pady=5)

root.mainloop()