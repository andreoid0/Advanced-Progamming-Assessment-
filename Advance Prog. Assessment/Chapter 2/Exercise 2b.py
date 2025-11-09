import tkinter as tk


root = tk.Tk()
root.title("GUI Pack Example")
root.geometry("400x300")


left_frame = tk.Frame(root, bd=5, relief=tk.RAISED)
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
right_frame = tk.Frame(root, bd=5, relief=tk.RAISED)
right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

label_a = tk.Label(left_frame, text="A", bg="#2c3e50", fg="white")
label_a.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

label_b = tk.Label(left_frame, text="B", bg="lightgray", fg="black")
label_b.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

label_c = tk.Label(right_frame, text="C", bg="lightgray", fg="black")
label_c.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

label_d = tk.Label(right_frame, text="D", bg="#2c3e50", fg="white")
label_d.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

root.mainloop()