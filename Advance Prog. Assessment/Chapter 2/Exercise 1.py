import tkinter as tk

window = tk.Tk()
window.title("Welcome")
window.geometry("400x200")
window.resizable(False, False)
window.config(bg="#d0f0c0")

welcome_label = tk.Label(window, text="Welcome to Tkinter!", 
                         font=("Helvetica", 18, "bold"), bg="#d0f0c0")
welcome_label.pack(expand=True)

window.mainloop()
