import tkinter as tk
from tkinter import messagebox
import sqlite3

# ================= DATABASE =================
conn = sqlite3.connect("student_id_cards.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    roll_no TEXT,
    branch TEXT,
    year TEXT
)
""")

conn.commit()

# ================= FUNCTIONS =================
def save_data():
    name = entry_name.get()
    roll = entry_roll.get()
    branch = entry_branch.get()
    year = entry_year.get()

    if name == "" or roll == "" or branch == "" or year == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    cursor.execute("""
    INSERT INTO students (name, roll_no, branch, year)
    VALUES (?, ?, ?, ?)
    """, (name, roll, branch, year))

    conn.commit()

    # Display ID Card
    card_text.set(
        f"===== STUDENT ID CARD =====\n\n"
        f"Name : {name}\n"
        f"Roll No : {roll}\n"
        f"Branch : {branch}\n"
        f"Year : {year}"
    )

    messagebox.showinfo("Success", "Data Saved Successfully!")

    # Clear fields
    entry_name.delete(0, tk.END)
    entry_roll.delete(0, tk.END)
    entry_branch.delete(0, tk.END)
    entry_year.delete(0, tk.END)

# ================= GUI =================
root = tk.Tk()
root.title("Student ID Card Generator")
root.geometry("400x500")
root.config(bg="lightblue")

heading = tk.Label(
    root,
    text="Student ID Card Generator",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
heading.pack(pady=10)

# Name
tk.Label(root, text="Student Name", bg="lightblue", font=("Arial", 12)).pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack(pady=5)

# Roll No
tk.Label(root, text="Roll Number", bg="lightblue", font=("Arial", 12)).pack()
entry_roll = tk.Entry(root, width=30)
entry_roll.pack(pady=5)

# Branch
tk.Label(root, text="Branch", bg="lightblue", font=("Arial", 12)).pack()
entry_branch = tk.Entry(root, width=30)
entry_branch.pack(pady=5)

# Year
tk.Label(root, text="Year", bg="lightblue", font=("Arial", 12)).pack()
entry_year = tk.Entry(root, width=30)
entry_year.pack(pady=5)

# Button
save_btn = tk.Button(
    root,
    text="Generate ID Card",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    command=save_data
)
save_btn.pack(pady=15)

# ID Card Display
card_text = tk.StringVar()

card_label = tk.Label(
    root,
    textvariable=card_text,
    font=("Courier", 12),
    bg="white",
    width=30,
    height=10,
    relief="solid",
    justify="left"
)
card_label.pack(pady=10)

root.mainloop()

# Close database connection
conn.close()