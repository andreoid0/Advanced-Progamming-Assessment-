import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import csv
import os

FILENAME = "studentMarks.txt"


class StudentManager:
    """Student Management System with GUI"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("750x600")
        self.root.config(bg="#f0f0f0")
        
        self.students = []
        self.load_data()
        self.create_widgets()
        
    def grade(self, percentage):
        """Calculate grade from percentage"""
        if percentage >= 70:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D"
        return "F"
    
    def ensure_file(self):
        """Create empty file if missing"""
        if not os.path.exists(FILENAME):
            with open(FILENAME, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["StudentCode", "Name", "CW1", "CW2", "CW3", "Exam"])
    
    def load_data(self):
        """Load student data from CSV file"""
        self.ensure_file()
        self.students = []
        
        try:
            with open(FILENAME, "r") as f:
                reader = csv.reader(f)
                next(reader, None)  
                
                for row in reader:
                    if len(row) < 6:
                        continue
                    
                    code, name = row[0].strip(), row[1].strip()
                    try:
                        c1, c2, c3, exam = map(int, row[2:6])
                        cw_total = c1 + c2 + c3
                        overall = cw_total + exam
                        percent = (overall / 160) * 100
                        
                        self.students.append({
                            "code": code,
                            "name": name,
                            "cw1": c1,
                            "cw2": c2,
                            "cw3": c3,
                            "cw_total": cw_total,
                            "exam": exam,
                            "percent": percent,
                            "grade": self.grade(percent)
                        })
                    except ValueError:
                        continue
        except FileNotFoundError:
            messagebox.showwarning("Warning", f"{FILENAME} not found. Created new file.")
            self.ensure_file()
    
    def save_data(self):
        """Save student data to CSV file"""
        try:
            with open(FILENAME, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["StudentCode", "Name", "CW1", "CW2", "CW3", "Exam"])
                
                for s in self.students:
                    writer.writerow([
                        s["code"], s["name"],
                        s["cw1"], s["cw2"], s["cw3"],
                        s["exam"]
                    ])
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")
    
    def create_widgets(self):
        """Create GUI widgets"""
        title_frame = tk.Frame(self.root, bg="#B4A7D6", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        tk.Label(
            title_frame,
            text="Student Management System",
            font=("Arial", 20, "bold"),
            bg="#B4A7D6",
            fg="#4A4A4A"
        ).pack(pady=15)
        
        btn_frame1 = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame1.pack(pady=10)
        
        btn_style = {
            "font": ("Arial", 10),
            "width": 15,
            "height": 2,
            "bg": "#A8D8EA",
            "fg": "#4A4A4A",
            "activebackground": "#8FC9E3",
            "cursor": "hand2"
        }
        
        tk.Button(btn_frame1, text="View All", command=self.view_all, **btn_style).pack(side="left", padx=5)
        tk.Button(btn_frame1, text="Highest Score", command=self.highest, **btn_style).pack(side="left", padx=5)
        tk.Button(btn_frame1, text="Lowest Score", command=self.lowest, **btn_style).pack(side="left", padx=5)
        
        btn_frame2 = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame2.pack(pady=5)
        
        crud_style = btn_style.copy()
        crud_style["bg"] = "#B8E6B8"
        crud_style["activebackground"] = "#A0D8A0"
        
        tk.Button(btn_frame2, text="Add Student", command=self.add_record, **crud_style).pack(side="left", padx=5)
        tk.Button(btn_frame2, text="Update Student", command=self.update_record, **crud_style).pack(side="left", padx=5)
        tk.Button(btn_frame2, text="Delete Student", command=self.delete_record, 
                 bg="#FFB6B9", activebackground="#FFA0A4", font=("Arial", 10), 
                 width=15, height=2, fg="#4A4A4A", cursor="hand2").pack(side="left", padx=5)
        
        tk.Button(btn_frame2, text="Sort Records", command=self.sort_records,
                 bg="#FFE5B4", activebackground="#FFD699", font=("Arial", 10),
                 width=15, height=2, fg="#4A4A4A", cursor="hand2").pack(side="left", padx=5)
        
        select_frame = tk.Frame(self.root, bg="#f0f0f0")
        select_frame.pack(pady=10)
        
        tk.Label(select_frame, text="Select Student:", font=("Arial", 11), bg="#f0f0f0").pack(side="left", padx=5)
        
        self.combo = ttk.Combobox(select_frame, width=30, state="readonly", font=("Arial", 10))
        self.combo.pack(side="left", padx=5)
        self.refresh_combo()
        
        tk.Button(select_frame, text="View Individual", command=self.view_one,
                 bg="#DDA0DD", activebackground="#D291D2", font=("Arial", 10),
                 fg="#4A4A4A", cursor="hand2", width=15, height=1).pack(side="left", padx=5)
        
        display_frame = tk.Frame(self.root, bg="#f0f0f0")
        display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(display_frame, text="Student Information", font=("Arial", 11, "bold"),
                bg="#C9B6E4", fg="#4A4A4A", pady=5).pack(fill=tk.X)
        
        text_frame = tk.Frame(display_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_display = tk.Text(
            text_frame,
            font=("Courier New", 10),
            relief="solid",
            borderwidth=1,
            yscrollcommand=scrollbar.set,
            wrap=tk.WORD
        )
        self.text_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_display.yview)
    
    def refresh_combo(self):
        """Refresh combobox with current student list"""
        self.combo["values"] = [f"{s['name']} ({s['code']})" for s in self.students]
        if not self.students:
            self.combo.set("")
    
    def display_student(self, student):
        """Display a single student's information"""
        info = f"{'='*50}\n"
        info += f"Name:              {student['name']}\n"
        info += f"Student Code:      {student['code']}\n"
        info += f"Coursework 1:      {student['cw1']}/20\n"
        info += f"Coursework 2:      {student['cw2']}/20\n"
        info += f"Coursework 3:      {student['cw3']}/20\n"
        info += f"Total Coursework:  {student['cw_total']}/60\n"
        info += f"Exam Mark:         {student['exam']}/100\n"
        info += f"Overall:           {student['percent']:.2f}%\n"
        info += f"Grade:             {student['grade']}\n"
        info += f"{'='*50}\n\n"
        self.text_display.insert(tk.END, info)
    
    def view_all(self):
        """Display all student records"""
        self.text_display.delete(1.0, tk.END)
        
        if not self.students:
            self.text_display.insert(tk.END, "No student records found.\n")
            return
        
        self.text_display.insert(tk.END, f"{'='*50}\n")
        self.text_display.insert(tk.END, "ALL STUDENT RECORDS\n")
        self.text_display.insert(tk.END, f"{'='*50}\n\n")
        
        total_percent = 0
        for student in self.students:
            self.display_student(student)
            total_percent += student["percent"]
        
        avg = total_percent / len(self.students)
        self.text_display.insert(tk.END, f"{'='*50}\n")
        self.text_display.insert(tk.END, f"Total Students:    {len(self.students)}\n")
        self.text_display.insert(tk.END, f"Average Percentage: {avg:.2f}%\n")
        self.text_display.insert(tk.END, f"{'='*50}\n")
    
    def view_one(self):
        """Display individual student record"""
        self.text_display.delete(1.0, tk.END)
        selection = self.combo.get()
        
        if not selection:
            self.text_display.insert(tk.END, "Please select a student from the dropdown.\n")
            return
        
        for student in self.students:
            if f"{student['name']} ({student['code']})" == selection:
                self.text_display.insert(tk.END, "INDIVIDUAL STUDENT RECORD\n\n")
                self.display_student(student)
                return
    
    def highest(self):
        """Display student with highest score"""
        if not self.students:
            messagebox.showinfo("Info", "No student records available.")
            return
        
        best = max(self.students, key=lambda x: x["percent"])
        self.text_display.delete(1.0, tk.END)
        self.text_display.insert(tk.END, "HIGHEST SCORING STUDENT\n\n")
        self.display_student(best)
    
    def lowest(self):
        """Display student with lowest score"""
        if not self.students:
            messagebox.showinfo("Info", "No student records available.")
            return
        
        worst = min(self.students, key=lambda x: x["percent"])
        self.text_display.delete(1.0, tk.END)
        self.text_display.insert(tk.END, "LOWEST SCORING STUDENT\n\n")
        self.display_student(worst)
    
    def sort_records(self):
        """Sort student records by percentage"""
        if not self.students:
            messagebox.showinfo("Info", "No records to sort.")
            return
        
        ascending = messagebox.askyesno("Sort Order", "Sort in ascending order?\n\n(Yes = Low to High, No = High to Low)")
        self.students.sort(key=lambda x: x["percent"], reverse=not ascending)
        self.save_data()
        self.refresh_combo()
        self.view_all()
        messagebox.showinfo("Success", "Records sorted successfully!")
    
    def add_record(self):
        """Add a new student record"""
        code = simpledialog.askstring("Add Student", "Enter student code:")
        if not code:
            return
        
        if any(s["code"] == code for s in self.students):
            messagebox.showerror("Error", "Student code already exists!")
            return
        
        name = simpledialog.askstring("Add Student", "Enter student name:")
        if not name:
            return
        
        try:
            cw1 = int(simpledialog.askstring("Add Student", "Enter Coursework 1 mark (0-20):"))
            if not 0 <= cw1 <= 20:
                raise ValueError("Coursework 1 must be between 0 and 20")
            
            cw2 = int(simpledialog.askstring("Add Student", "Enter Coursework 2 mark (0-20):"))
            if not 0 <= cw2 <= 20:
                raise ValueError("Coursework 2 must be between 0 and 20")
            
            cw3 = int(simpledialog.askstring("Add Student", "Enter Coursework 3 mark (0-20):"))
            if not 0 <= cw3 <= 20:
                raise ValueError("Coursework 3 must be between 0 and 20")
            
            exam = int(simpledialog.askstring("Add Student", "Enter exam mark (0-100):"))
            if not 0 <= exam <= 100:
                raise ValueError("Exam mark must be between 0 and 100")
            
            cw_total = cw1 + cw2 + cw3
            overall = cw_total + exam
            percent = (overall / 160) * 100
            
            self.students.append({
                "code": code,
                "name": name,
                "cw1": cw1,
                "cw2": cw2,
                "cw3": cw3,
                "cw_total": cw_total,
                "exam": exam,
                "percent": percent,
                "grade": self.grade(percent)
            })
            
            self.save_data()
            self.refresh_combo()
            messagebox.showinfo("Success", f"Student '{name}' added successfully!")
            
        except (ValueError, TypeError) as e:
            messagebox.showerror("Error", f"Invalid input: {str(e)}")
    
    def delete_record(self):
        """Delete a student record"""
        selection = self.combo.get()
        
        if not selection:
            messagebox.showinfo("Info", "Please select a student to delete.")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete:\n{selection}?")
        if not confirm:
            return
        
        for student in self.students:
            if f"{student['name']} ({student['code']})" == selection:
                self.students.remove(student)
                self.save_data()
                self.refresh_combo()
                self.text_display.delete(1.0, tk.END)
                self.text_display.insert(tk.END, f"Deleted: {student['name']} ({student['code']})\n")
                messagebox.showinfo("Success", "Student record deleted successfully!")
                return
    
    def update_record(self):
        """Update a student's exam mark"""
        selection = self.combo.get()
        
        if not selection:
            messagebox.showinfo("Info", "Please select a student to update.")
            return
        
        for student in self.students:
            if f"{student['name']} ({student['code']})" == selection:
                try:
                    new_exam = simpledialog.askstring("Update Exam Mark", 
                                                     f"Current exam mark: {student['exam']}\n\nEnter new exam mark (0-100):")
                    if new_exam is None:
                        return
                    
                    new_exam = int(new_exam)
                    if not 0 <= new_exam <= 100:
                        raise ValueError("Exam mark must be between 0 and 100")
                    
                    student["exam"] = new_exam
                    overall = student["cw_total"] + new_exam
                    student["percent"] = (overall / 160) * 100
                    student["grade"] = self.grade(student["percent"])
                    
                    self.save_data()
                    self.refresh_combo()
                    messagebox.showinfo("Success", "Exam mark updated successfully!")
                    self.view_one()
                    return
                    
                except (ValueError, TypeError) as e:
                    messagebox.showerror("Error", f"Invalid input: {str(e)}")
                return


def main():
    root = tk.Tk()
    app = StudentManager(root)
    root.mainloop()


if __name__ == "__main__":
    main()