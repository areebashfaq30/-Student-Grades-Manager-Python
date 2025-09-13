import os
import csv
import tkinter as tk
from tkinter import ttk, messagebox

FILENAME = 'students.csv'
students = []  # in-memory list of student dicts

def load_data():
    if not os.path.exists(FILENAME):
        return
    try:
        with open(FILENAME, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    math = int(row['Math'])
                    eng = int(row['English'])
                    sci = int(row['Science'])
                except Exception:
                    continue
                students.append({
                    'id': row['ID'],
                    'name': row['Name'],
                    'math': math,
                    'english': eng,
                    'science': sci
                })
    except Exception as e:
        messagebox.showerror("Load Error", "Failed to load data: {0}".format(str(e)))

def save_data():
    try:
        with open(FILENAME, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Name', 'Math', 'English', 'Science'])
            for s in students:
                writer.writerow([s['id'], s['name'], s['math'], s['english'], s['science']])
    except Exception as e:
        messagebox.showerror("Save Error", "Failed to save data: {0}".format(str(e)))

def populate_tree(records=None):
    for it in tree.get_children():
        tree.delete(it)
    source = records if records is not None else students
    for s in source:
        tree.insert('', 'end', values=[s['id'], s['name'], s['math'], s['english'], s['science']])

def clear_form():
    id_var.set('')
    name_var.set('')
    math_var.set('')
    eng_var.set('')
    sci_var.set('')

def add_student():
    sid = id_var.get().strip()
    name = name_var.get().strip()
    m = math_var.get().strip()
    e = eng_var.get().strip()
    s = sci_var.get().strip()

    if sid == '' or name == '':
        messagebox.showwarning("Input Error", "ID and Name are required.")
        return

    try:
        m_int = int(m)
        e_int = int(e)
        s_int = int(s)
    except Exception:
        messagebox.showwarning("Input Error", "Marks must be integers.")
        return

    for val in (m_int, e_int, s_int):
        if val < 0 or val > 100:
            messagebox.showwarning("Input Error", "Marks should be between 0 and 100.")
            return

    for st in students:
        if st['id'] == sid:
            messagebox.showwarning("Duplicate", "This Student ID already exists.")
            return

    new = {'id': sid, 'name': name, 'math': m_int, 'english': e_int, 'science': s_int}
    students.append(new)
    populate_tree()
    save_data()
    clear_form()
    messagebox.showinfo("Success", "Student added and saved to students.csv.")

def search_student():
    q = search_var.get().strip().lower()
    if q == '':
        messagebox.showinfo("Search", "Search box is empty. Use 'Show All'.")
        return
    filtered = []
    for st in students:
        if q in st['id'].lower() or q in st['name'].lower():
            filtered.append(st)
    populate_tree(filtered)

def show_all():
    search_var.set('')
    populate_tree()

def show_stats():
    if len(students) == 0:
        messagebox.showinfo("Statistics", "No student data available.")
        return
    math_list = [st['math'] for st in students]
    eng_list = [st['english'] for st in students]
    sci_list = [st['science'] for st in students]

    def compute(arr):
        avg = float(sum(arr)) / len(arr)
        return (avg, max(arr), min(arr))

    math_avg, math_max, math_min = compute(math_list)
    eng_avg, eng_max, eng_min = compute(eng_list)
    sci_avg, sci_max, sci_min = compute(sci_list)

    text = ("Math    - Avg: {0:.2f}, High: {1}, Low: {2}\n"
            "English - Avg: {3:.2f}, High: {4}, Low: {5}\n"
            "Science - Avg: {6:.2f}, High: {7}, Low: {8}").format(
        math_avg, math_max, math_min,
        eng_avg, eng_max, eng_min,
        sci_avg, sci_max, sci_min
    )
    messagebox.showinfo("Statistics", text)

def on_closing():
    save_data()
    root.destroy()

# -------- GUI setup --------
root = tk.Tk()
root.title("Student Grades Manager")
root.geometry('780x520')

id_var = tk.StringVar()
name_var = tk.StringVar()
math_var = tk.StringVar()
eng_var = tk.StringVar()
sci_var = tk.StringVar()
search_var = tk.StringVar()

form_frame = tk.Frame(root, padx=10, pady=10)
form_frame.pack(fill='x')

tk.Label(form_frame, text='Student ID').grid(row=0, column=0, sticky='w')
tk.Entry(form_frame, textvariable=id_var, width=18).grid(row=0, column=1, padx=5)
tk.Label(form_frame, text='Name').grid(row=0, column=2, sticky='w')
tk.Entry(form_frame, textvariable=name_var, width=25).grid(row=0, column=3, padx=5)

tk.Label(form_frame, text='Math').grid(row=1, column=0, sticky='w')
tk.Entry(form_frame, textvariable=math_var, width=10).grid(row=1, column=1, padx=5)
tk.Label(form_frame, text='English').grid(row=1, column=2, sticky='w')
tk.Entry(form_frame, textvariable=eng_var, width=10).grid(row=1, column=3, padx=5)
tk.Label(form_frame, text='Science').grid(row=1, column=4, sticky='w')
tk.Entry(form_frame, textvariable=sci_var, width=10).grid(row=1, column=5, padx=5)

btn_frame = tk.Frame(root, padx=10, pady=6)
btn_frame.pack(fill='x')

tk.Button(btn_frame, text='Add Student', command=add_student).pack(side='left', padx=6)
tk.Entry(btn_frame, textvariable=search_var, width=25).pack(side='left', padx=6)
tk.Button(btn_frame, text='Search', command=search_student).pack(side='left', padx=6)
tk.Button(btn_frame, text='Show All', command=show_all).pack(side='left', padx=6)
tk.Button(btn_frame, text='Show Stats', command=show_stats).pack(side='left', padx=6)

table_frame = tk.Frame(root, padx=10, pady=10)
table_frame.pack(fill='both', expand=True)

cols = ('ID', 'Name', 'Math', 'English', 'Science')
tree = ttk.Treeview(table_frame, columns=cols, show='headings')
for c in cols:
    tree.heading(c, text=c)
    tree.column(c, anchor='center', width=120)

vsb = ttk.Scrollbar(table_frame, orient='vertical', command=tree.yview)
tree.configure(yscrollcommand=vsb.set)
tree.pack(side='left', fill='both', expand=True)
vsb.pack(side='right', fill='y')

load_data()
populate_tree()

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()
