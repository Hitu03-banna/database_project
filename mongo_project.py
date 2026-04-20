from tkinter import *
from pymongo import MongoClient
from tkinter import messagebox

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["school"]
students = db["students"]

# main window
root = Tk()
root.title("Student Management System")
# window size
width = 600
height = 450

# screen size
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# center position calculate
x = int((screen_width/2) - (width/2))
y = int((screen_height/2) - (height/2))

# apply geometry
root.geometry(f"{width}x{height}+{x}+{y}")
root.config(bg="#2c3e50")  # background color

# title
Label(root, text="Student Management System",
      font=("Arial", 16, "bold"),
      bg="#2c3e50", fg="white").grid(row=0, column=0, columnspan=2, pady=10)

# labels
Label(root, text="Roll No", bg="#2c3e50", fg="white").grid(row=1, column=0, pady=5)
Label(root, text="Name", bg="#2c3e50", fg="white").grid(row=2, column=0, pady=5)
Label(root, text="Marks", bg="#2c3e50", fg="white").grid(row=3, column=0, pady=5)

# entry fields
roll = Entry(root)
name = Entry(root)
marks = Entry(root)

roll.grid(row=1, column=1, pady=5,padx=10)
name.grid(row=2, column=1, pady=5,padx=10)
marks.grid(row=3, column=1, pady=5,padx=10)

# functions
def add_student():
    students.insert_one({
        "roll": roll.get(),
        "name": name.get(),
        "marks": marks.get()
    })
    messagebox.showinfo("Success", "Student Added")

def view_student():
    data = students.find()
    text.delete(1.0, END)
    for s in data:
        text.insert(END, f"{s['roll']}  {s['name']}  {s['marks']}\n")

def update_student():
    students.update_one(
        {"roll": roll.get()},
        {"$set": {"marks": marks.get()}}
    )
    messagebox.showinfo("Success", "Marks Updated")

def delete_student():
    students.delete_one({"roll": roll.get()})
    messagebox.showinfo("Success", "Student Deleted")

# buttons (with colors)
Button(root, text="Add", bg="#09883e", fg="white", width=10, command=add_student).grid(row=4, column=0, pady=10)
Button(root, text="View", bg="#0691ee", fg="white", width=10, command=view_student).grid(row=4, column=1)
Button(root, text="Update", bg="#c27f13", fg="white", width=10, command=update_student).grid(row=5, column=0)
Button(root, text="Delete", bg="#4d0b04", fg="white", width=10, command=delete_student).grid(row=5, column=1)

# output box
text = Text(root, height=10, width=50, bg="#2d7483")
text.grid(row=6, column=0, columnspan=2, pady=10)

root.mainloop()