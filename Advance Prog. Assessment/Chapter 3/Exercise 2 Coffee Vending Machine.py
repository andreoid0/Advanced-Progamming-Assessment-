import tkinter as tk
from tkinter import messagebox, PhotoImage

def order_coffee():
    coffee_type = coffee_var.get()
    sugar = sugar_var.get()
    milk = milk_var.get()
    messagebox.showinfo("Order", f"You ordered {coffee_type} coffee\nSugar: {sugar}\nMilk: {milk}")

root = tk.Tk()
root.title("Coffee Vending Machine")
root.geometry("300x300")
root.config(bg="#f2e3c9")

coffee_var = tk.StringVar(value="Espresso")
sugar_var = tk.StringVar(value="With Sugar")
milk_var = tk.StringVar(value="With Milk")

# Coffee Image (optional: replace with your image path)
try:
    img = PhotoImage(file="coffee.png")
    tk.Label(root, image=img, bg="#f2e3c9").pack(pady=5)
except:
    tk.Label(root, text="☕", font=("Arial", 30), bg="#f2e3c9").pack()

tk.Label(root, text="Select your coffee:", bg="#f2e3c9").pack()
coffee_menu = tk.OptionMenu(root, coffee_var, "Espresso", "Cappuccino", "Latte", "Americano")
coffee_menu.pack(pady=5)

tk.Label(root, text="Sugar:", bg="#f2e3c9").pack()
tk.OptionMenu(root, sugar_var, "With Sugar", "No Sugar").pack(pady=5)

tk.Label(root, text="Milk:", bg="#f2e3c9").pack()
tk.OptionMenu(root, milk_var, "With Milk", "No Milk").pack(pady=5)

tk.Button(root, text="Confirm Order", command=order_coffee, bg="brown", fg="white").pack(pady=10)

root.mainloop()
