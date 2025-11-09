import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Student Management System")
root.geometry("400x700")
root.config(bg="white")

header_frame = tk.Frame(root, bg="#2c3e50", height=80)
header_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
header_frame.grid_propagate(False)

logo_label = tk.Label(header_frame, text="BATH SPA\nUNIVERSITY", 
                      font=("Arial", 14, "bold"), bg="#2c3e50", fg="white")
logo_label.pack(side=tk.LEFT, padx=20, pady=10)

campus_label = tk.Label(header_frame, text="RAK\nCAMPUS", 
                        font=("Arial", 14, "bold"), bg="#2c3e50", fg="white")
campus_label.pack(side=tk.LEFT, padx=10, pady=10)

title_frame = tk.Frame(root, bg="white")
title_frame.grid(row=1, column=0, columnspan=2, pady=20)

title_label = tk.Label(title_frame, text="Student Management System", 
                       font=("Arial", 16, "bold"), bg="white", fg="#2c3e50")
title_label.pack()

subtitle_label = tk.Label(title_frame, text="New Student Registration", 
                          font=("Arial", 12), bg="white", fg="#2c3e50")
subtitle_label.pack()

form_frame = tk.Frame(root, bg="white")
form_frame.grid(row=2, column=0, columnspan=2, padx=30, sticky="ew")

tk.Label(form_frame, text="Student Name", bg="white", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
name_entry = tk.Entry(form_frame, bg="#d3d3d3", font=("Arial", 10), width=35)
name_entry.grid(row=1, column=0, pady=5, ipady=5)

tk.Label(form_frame, text="Mobile Number", bg="white", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
mobile_entry = tk.Entry(form_frame, bg="#d3d3d3", font=("Arial", 10), width=35)
mobile_entry.grid(row=3, column=0, pady=5, ipady=5)

tk.Label(form_frame, text="Email Id", bg="white", font=("Arial", 10)).grid(row=4, column=0, sticky="w", pady=5)
email_entry = tk.Entry(form_frame, bg="#d3d3d3", font=("Arial", 10), width=35)
email_entry.grid(row=5, column=0, pady=5, ipady=5)

tk.Label(form_frame, text="Home Address", bg="white", font=("Arial", 10)).grid(row=6, column=0, sticky="w", pady=5)
address_entry = tk.Entry(form_frame, bg="#d3d3d3", font=("Arial", 10), width=35)
address_entry.grid(row=7, column=0, pady=5, ipady=5)

tk.Label(form_frame, text="Gender", bg="white", font=("Arial", 10)).grid(row=8, column=0, sticky="w", pady=5)
gender_var = tk.StringVar()
gender_combo = ttk.Combobox(form_frame, textvariable=gender_var, font=("Arial", 10), width=33, state="readonly")
gender_combo['values'] = ("Male", "Female", "Other")
gender_combo.grid(row=9, column=0, pady=5, ipady=5)

# Course Enrolled
tk.Label(form_frame, text="Course Enrolled", bg="white", font=("Arial", 10)).grid(row=10, column=0, sticky="w", pady=10)
course_var = tk.StringVar()
tk.Radiobutton(form_frame, text="BSc CC", variable=course_var, value="BSc CC", bg="white", font=("Arial", 10)).grid(row=11, column=0, sticky="w")
tk.Radiobutton(form_frame, text="BSc CY", variable=course_var, value="BSc CY", bg="white", font=("Arial", 10)).grid(row=12, column=0, sticky="w")
tk.Radiobutton(form_frame, text="BSc PSY", variable=course_var, value="BSc PSY", bg="white", font=("Arial", 10)).grid(row=13, column=0, sticky="w")
tk.Radiobutton(form_frame, text="BA & BM", variable=course_var, value="BA & BM", bg="white", font=("Arial", 10)).grid(row=14, column=0, sticky="w")

tk.Label(form_frame, text="Languages known", bg="white", font=("Arial", 10)).grid(row=15, column=0, sticky="w", pady=10)
english_var = tk.IntVar()
tagalog_var = tk.IntVar()
hindi_var = tk.IntVar()
tk.Checkbutton(form_frame, text="English", variable=english_var, bg="white", font=("Arial", 10)).grid(row=16, column=0, sticky="w")
tk.Checkbutton(form_frame, text="Tagalog", variable=tagalog_var, bg="white", font=("Arial", 10)).grid(row=17, column=0, sticky="w")
tk.Checkbutton(form_frame, text="Hindi/Urdu", variable=hindi_var, bg="white", font=("Arial", 10)).grid(row=18, column=0, sticky="w")

tk.Label(form_frame, text="Rate your English communication skills", bg="white", font=("Arial", 10)).grid(row=19, column=0, sticky="w", pady=10)
rating_scale = tk.Scale(form_frame, from_=0, to=10, orient=tk.HORIZONTAL, bg="white", length=300, troughcolor="#3498db")
rating_scale.grid(row=20, column=0, pady=5)

button_frame = tk.Frame(root, bg="white")
button_frame.grid(row=3, column=0, columnspan=2, pady=30)

def submit_form():
    print("Form Submitted")

def clear_form():
    name_entry.delete(0, tk.END)
    mobile_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    gender_combo.set('')
    course_var.set('')
    english_var.set(0)
    tagalog_var.set(0)
    hindi_var.set(0)
    rating_scale.set(0)

submit_btn = tk.Button(button_frame, text="Submit", bg="#2c3e50", fg="white", 
                       font=("Arial", 12, "bold"), width=12, command=submit_form)
submit_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(button_frame, text="Clear", bg="#2c3e50", fg="white", 
                      font=("Arial", 12, "bold"), width=12, command=clear_form)
clear_btn.grid(row=0, column=1, padx=10)

# Start the GUI
root.mainloop()