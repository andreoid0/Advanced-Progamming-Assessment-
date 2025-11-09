import tkinter as tk

def draw_shape():
    canvas.delete("all")
    shape = shape_var.get()
    if shape == "Oval":
        canvas.create_oval(50, 50, 150, 100, fill="skyblue")
    elif shape == "Rectangle":
        canvas.create_rectangle(50, 50, 150, 100, fill="orange")
    elif shape == "Square":
        canvas.create_rectangle(70, 50, 130, 110, fill="green")
    elif shape == "Triangle":
        canvas.create_polygon(100, 50, 50, 130, 150, 130, fill="pink")

root = tk.Tk()
root.title("Draw Shape")
root.geometry("300x250")

shape_var = tk.StringVar(value="Oval")

tk.Label(root, text="Select a shape:").pack()
tk.OptionMenu(root, shape_var, "Oval", "Rectangle", "Square", "Triangle").pack(pady=5)

tk.Button(root, text="Draw", command=draw_shape).pack(pady=5)

canvas = tk.Canvas(root, width=200, height=150, bg="white")
canvas.pack(pady=10)

root.mainloop()
