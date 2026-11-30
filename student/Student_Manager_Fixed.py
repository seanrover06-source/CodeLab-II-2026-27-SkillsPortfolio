import tkinter as tk                                  
from tkinter import ttk, messagebox, simpledialog  
import csv                                            
import os                                            
root = tk.Tk()
root.title("Student Manager | Management System")
root.geometry("1100x720")               
root.minsize(950, 650)                    
root.configure(bg="#F5F6F7")

BG = "#F5F6F7"
NAVY = "#252A31"
BLUE = "#3D4652"
WHITE = "#FFFFFF"
DARK = "#252A31"
GREY = "#737B85"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RESOURCE_FILE = os.path.join(BASE_DIR, "resources", "studentMarks.txt")
SAME_FOLDER_FILE = os.path.join(BASE_DIR, "studentMarks.txt")

FILE_PATH = (
    RESOURCE_FILE
    if os.path.exists(RESOURCE_FILE)
    else SAME_FOLDER_FILE
)
students = []
def loadStudents():
    global students
    students = []

    if not os.path.exists(FILE_PATH):
        messagebox.showerror("Error", "studentMarks.txt could not be found.")
        return

    try:
        with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:
            rows = list(csv.reader(file))

        if not rows:
            raise ValueError("The file is empty.")

        if not rows[0] or not rows[0][0].strip().isdigit():
            raise ValueError("The first row must contain the number of student records.")
        expected = int(rows[0][0])

        for n, row in enumerate(rows[1:], start=2):
            if not row:
                continue
            if len(row) != 6:
                raise ValueError(f"Row {n} must contain 6 values.")

            s = {
                "code": row[0].strip(),
                "name": row[1].strip(),
                "coursework1": int(row[2]),
                "coursework2": int(row[3]),
                "coursework3": int(row[4]),
                "exam": int(row[5])
            }

            if not s["code"].isdigit() or not 1000 <= int(s["code"]) <= 9999:
                raise ValueError(f"Invalid student code on row {n}.")
            if not s["name"]:
                raise ValueError(f"Missing name on row {n}.")
            if any(not 0 <= s[k] <= 20 for k in ("coursework1", "coursework2", "coursework3")):
                raise ValueError(f"Invalid coursework marks on row {n}.")
            if not 0 <= s["exam"] <= 100:
                raise ValueError(f"Invalid exam mark on row {n}.")
            if any(x["code"] == s["code"] for x in students):
                raise ValueError(f"Duplicate student code: {s['code']}.")

            students.append(s)

        if expected != len(students):
            messagebox.showwarning("Warning", f"Expected {expected} records, loaded {len(students)}.")

    except (ValueError, IndexError, OSError) as e:
        students = []
        messagebox.showerror("File Error", str(e))

def save_students():
    try:
        folder = os.path.dirname(FILE_PATH)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([len(students)])

            for student in students:
                writer.writerow([
                    student["code"],
                    student["name"],
                    student["coursework1"],
                    student["coursework2"],
                    student["coursework3"],
                    student["exam"]
                ])

        return True

    except (OSError, KeyError) as e:
        messagebox.showerror("Error", f"Could not save student records:\n{e}")
        return False

def refresh_table(data=None):
    for item in tree.get_children():
        tree.delete(item)

    records = students if data is None else data

    for student in records:
        total = (
            student["coursework1"]
            + student["coursework2"]
            + student["coursework3"]
            + student["exam"]
        )

        tree.insert(
            "",
            "end",
            values=(
                student["code"],
                student["name"],
                student["coursework1"],
                student["coursework2"],
                student["coursework3"],
                student["exam"],
                total
            )
        )

    count_label.config(text=f"{len(students)} students")

def view_all():
    refresh_table()
    status_label.config(text="Showing all student records")

def view_individual():
    search = simpledialog.askstring(
        "Find Student",
        "Enter student name or student code:"
    )
    if not search:
        return


    search = search.strip().lower()


    results = [
        s for s in students
        if search == s["code"].lower()
        or search == s["name"].lower()
    ]

    if not results:
        messagebox.showwarning(
            "Not Found",
            "Student record not found!"
        )
        return

    refresh_table(results)
    status_label.config(text=f"Found {len(results)} matching record(s)")

def highest_total():
    if not students:
        messagebox.showwarning("No Records", "No students available.")
        return

    def total_marks(student):
        return (
            student["coursework1"]
            + student["coursework2"]
            + student["coursework3"]
            + student["exam"]
        )

    highest = max(students, key=total_marks)
    refresh_table([highest])

    messagebox.showinfo(
        "Highest Student",
        f'Name: {highest["name"]}\n'
        f'Code: {highest["code"]}\n'
        f'Total Marks: {total_marks(highest)}'
    )

def lowest_total():
    if not students:
        messagebox.showwarning("No Records", "No students available.")
        return

    def total_marks(student):
        return (
            student["coursework1"]
            + student["coursework2"]
            + student["coursework3"]
            + student["exam"]
        )

    lowest = min(students, key=total_marks)
    refresh_table([lowest])

    messagebox.showinfo(
        "Lowest Student",
        f'Name: {lowest["name"]}\n'
        f'Code: {lowest["code"]}\n'
        f'Total Marks: {total_marks(lowest)}'
    )

def sort_students():
    if not students:
        messagebox.showwarning("No Records", "No students available.")
        return

    sort_window = tk.Toplevel(root)
    sort_window.title("Sort Student Records")
    sort_window.geometry("380x260")
    sort_window.configure(bg=BG)
    sort_window.resizable(False, False)

    tk.Label(
        sort_window,
        text="Sort student records",
        font=("Segoe UI", 16, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=(22, 12))

    tk.Label(
        sort_window,
        text="Choose sorting order:",
        font=("Segoe UI", 10),
        bg=BG,
        fg=GREY
    ).pack(pady=(0, 12))

    def apply_sort(reverse):
        sorted_data = sorted(
            students,
            key=lambda s: s["name"].lower(),   
            reverse=reverse
        )
        refresh_table(sorted_data)

        order = "Descending" if reverse else "Ascending"
        status_label.config(text=f"Sorted by name: {order}")

        sort_window.destroy()

    tk.Button(
        sort_window,
        text="Ascending (A–Z)",
        bg=BLUE,
        fg=WHITE,
        font=("Segoe UI", 10),
        width=24,
        pady=8,
        relief="flat",
        cursor="hand2",
        command=lambda: apply_sort(False)
    ).pack(pady=4)

    tk.Button(
        sort_window,
        text="Descending (Z–A)",
        bg="#E9EBEE",
        fg=DARK,
        font=("Segoe UI", 10),
        width=24,
        pady=8,
        relief="flat",
        cursor="hand2",
        command=lambda: apply_sort(True)
    ).pack(pady=4)

def student_form(title, existing=None, callback=None):
    window = tk.Toplevel(root)
    window.title(title)
    window.geometry("440x560")
    window.configure(bg=WHITE)
    window.resizable(False, False)

    tk.Label(
        window,
        text=title,
        font=("Segoe UI", 17, "bold"),
        bg=WHITE,
        fg=DARK,
        pady=12
    ).pack(fill="x")

    form = tk.Frame(window, bg=WHITE, padx=35, pady=12)
    form.pack(fill="both", expand=True)

    entries = {}
    fields = [
        ("Student Code", "code"),
        ("Student Name", "name"),
        ("Coursework 1 (0-20)", "coursework1"),
        ("Coursework 2 (0-20)", "coursework2"),
        ("Coursework 3 (0-20)", "coursework3"),
        ("Exam (0-100)", "exam")
    ]

    values = existing if existing else {}

    for label_text, key in fields:
        tk.Label(
            form,
            text=label_text,
            font=("Segoe UI", 9),
            bg=WHITE,
            fg=GREY
        ).pack(anchor="w", pady=(6, 2))

        entry = tk.Entry(
            form,
            font=("Segoe UI", 10),
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground="#DDE1E5",
            highlightcolor=BLUE
        )
        entry.pack(fill="x", ipady=6, pady=(0, 3))

        if key in values:
            entry.insert(0, str(values[key]))

        entries[key] = entry

    def submit():
        code_value = entries["code"].get().strip()
        name = entries["name"].get().strip()

        if not code_value or not name:
            messagebox.showwarning(
                "Missing Information",
                "Please enter the student code and name.",
                parent=window
            )
            return

        if not code_value.isdigit() or not 1000 <= int(code_value) <= 9999:
            messagebox.showerror(
                "Invalid Code",
                "Student code must be a 4-digit number.",
                parent=window
            )
            return

        try:
            coursework1 = int(entries["coursework1"].get())
            coursework2 = int(entries["coursework2"].get())
            coursework3 = int(entries["coursework3"].get())
            exam = int(entries["exam"].get())

            coursework_marks = [coursework1, coursework2, coursework3]
            if any(mark < 0 or mark > 20 for mark in coursework_marks):
                raise ValueError("Coursework marks must be between 0 and 20.")

            if not 0 <= exam <= 100:
                raise ValueError("Exam mark must be between 0 and 100.")

        except ValueError as e:
            message = str(e) or "Please enter whole numbers only."
            messagebox.showerror("Invalid Marks", message, parent=window)
            return

        new_student = {
            "code": code_value,
            "name": name,
            "coursework1": coursework1,
            "coursework2": coursework2,
            "coursework3": coursework3,
            "exam": exam
        }

        if callback and callback(new_student):
            window.destroy()

    tk.Button(
        form,
        text="Save student record",
        bg=BLUE,
        fg=WHITE,
        font=("Segoe UI", 10, "bold"),
        pady=10,
        cursor="hand2",
        relief="flat",
        command=submit
    ).pack(fill="x", pady=18)

def add_student():
    def add_record(new_student):
       
        if any(s["code"] == new_student["code"] for s in students):
            messagebox.showerror(
                "Duplicate Code",
                "This student code already exists!"
            )
            return False

        students.append(new_student)

        if save_students():
            refresh_table()
            status_label.config(text="New student added successfully!")
            messagebox.showinfo(
                "Success",
                "Student record added and saved!"
            )
            return True

        
        students.pop()
        return False

  
    student_form("Add New Student", callback=add_record)


def delete_student():

    search = simpledialog.askstring(
        "Delete Student",
        "Enter student name or student code:"
    )


    if not search:
        return

    search = search.strip().lower()

    
    matches = [
        s for s in students
        if search == s["code"].lower()
        or search == s["name"].lower()
    ]

    if not matches:
        messagebox.showwarning(
            "Not Found",
            "Student record not found!"
        )
        return


    if len(matches) > 1:
        messagebox.showwarning(
            "Multiple Matches",
            "More than one student found. Please use their unique student code."
        )
        return

    student = matches[0]


    confirm = messagebox.askyesno(
        "Confirm Delete",
        f'Are you sure you want to delete:\n\n'
        f'{student["name"]} ({student["code"]})?'
    )

    if confirm:
        students.remove(student)

        if save_students():
            refresh_table()
            status_label.config(text="Student record deleted!")
            messagebox.showinfo(
                "Deleted",
                "Student record deleted successfully!"
            )
        else:
           
            students.append(student)

# MENU 8 - UPDATE STUDENT
def update_student():

    search = simpledialog.askstring(
        "Update Student",
        "Enter student name or student code:"
    )

    if not search:
        return

    search = search.strip().lower()

    matches = [
        s for s in students
        if search == s["code"].lower()
        or search == s["name"].lower()
    ]

    if not matches:
        messagebox.showwarning(
            "Not Found",
            "Student record not found!"
        )
        return

    if len(matches) > 1:
        messagebox.showwarning(
            "Multiple Matches",
            "Please search using the unique student code."
        )
        return

  
    old_student = matches[0]

    def update_record(new_student):
        

       
        for student in students:
            if (
                student is not old_student
                and student["code"] == new_student["code"]
            ):
                messagebox.showerror(
                    "Duplicate Code",
                    "This student code belongs to another student."
                )
                return False

      
        old_data = old_student.copy()

   
        old_student.update(new_student)

        if save_students():
            refresh_table()
            status_label.config(text="Student record updated!")
            messagebox.showinfo(
                "Updated",
                "Student record updated successfully!"
            )
            return True


        old_student.update(old_data)
        return False

 
    student_form(
        "Update Student Record",
        existing=old_student,
        callback=update_record
    )

header = tk.Frame(root, bg=WHITE, height=88)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="Student Manager",
    font=("Segoe UI", 21, "bold"),
    bg=WHITE,
    fg=DARK
).pack(anchor="w", padx=25, pady=(14, 0))

tk.Label(
    header,
    text="Student records",
    font=("Segoe UI", 9),
    bg=WHITE,
    fg=GREY
).pack(anchor="w", padx=27)


dashboard = tk.Frame(root, bg=BG)
dashboard.pack(fill="x", padx=25, pady=12)

count_label = tk.Label(
    dashboard,
    text="0 students",
    font=("Segoe UI", 10, "bold"),
    bg=WHITE,
    fg=DARK,
    padx=14,
    pady=9
)
count_label.pack(side="left")


tk.Label(
    dashboard,
    text="Manage, view, sort and update records",
    font=("Segoe UI", 9),
    bg=BG,
    fg=GREY
).pack(side="right", pady=9)


content = tk.Frame(root, bg=BG)
content.pack(fill="both", expand=True, padx=25, pady=(2, 12))


menu = tk.Frame(content, bg=WHITE, width=230)
menu.pack(side="left", fill="y", padx=(0, 16))
menu.pack_propagate(False)              
tk.Label(
    menu,
    text="ACTIONS",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=GREY
).pack(anchor="w", padx=15, pady=(17, 10))


def menu_button(text, command):
    
    tk.Button(
        menu,
        text=text,
        bg=WHITE,
        fg=DARK,
        activebackground="#F0F2F4",
        activeforeground=DARK,
        font=("Segoe UI", 9),
        relief="flat",
        cursor="hand2",
        anchor="w",                        
        padx=15,
        pady=9,
        command=command                    
    ).pack(fill="x", padx=9, pady=2)


menu_button("View all students", view_all)
menu_button("Find a student", view_individual)
menu_button("Highest total", highest_total)
menu_button("Lowest total", lowest_total)
menu_button("Sort records", sort_students)
menu_button("Add student", add_student)
menu_button("Delete student", delete_student)
menu_button("Update student", update_student)


tk.Button(
    menu,
    text="Exit application",
    bg=WHITE,
    fg=GREY,
    activebackground="#F0F2F4",
    activeforeground=DARK,
    font=("Segoe UI", 9),
    relief="flat",
    pady=10,
    cursor="hand2",
    command=root.destroy                   
).pack(side="bottom", fill="x", padx=9, pady=12)


table_frame = tk.Frame(content, bg=WHITE)
table_frame.pack(side="right", fill="both", expand=True)

tk.Label(
    table_frame,
    text="Student records",
    font=("Segoe UI", 13, "bold"),
    bg=WHITE,
    fg=DARK
).pack(anchor="w", padx=16, pady=13)
columns = (
    "Code",
    "Name",
    "Coursework 1",
    "Coursework 2",
    "Coursework 3",
    "Exam",
    "Total"
)

style = ttk.Style()
style.theme_use("clam")                 

style.configure(
    "Treeview",
    background=WHITE,
    foreground=DARK,
    rowheight=34,
    fieldbackground=WHITE,
    font=("Segoe UI", 9)
)

style.configure(
    "Treeview.Heading",
    background="#EEF0F2",
    foreground=DARK,
    font=("Segoe UI", 9, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", "#E1E5E9")],
    foreground=[("selected", DARK)]
)
tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)
for col in columns:
    tree.heading(col, text=col.upper())

    if col == "Name":
        tree.column(col, width=150, anchor="w")     
    else:
        tree.column(col, width=75, anchor="center")    
scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True, padx=(12, 0), pady=5)
scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=5)

status_label = tk.Label(
    root,
    text="Welcome to Student Manager!",
    font=("Arial", 10, "bold"),
    bg=WHITE,
    fg=GREY,
    anchor="w",
    padx=20,
    pady=12
)
status_label.pack(fill="x", side="bottom")

loadStudents()
refresh_table()

root.mainloop()