import tkinter as tk

root = tk.Tk()
root.title("Pehla Tkinter Code")


def add_task():
    name = entry.get().strip()

    if not name:
        entry.focus()
        return

    task = f"{name} - {category.get()} ({hours.get()}h)"

    if urgent.get():
        task = "URGENT: " + task

    tasks.insert("end", task)
    entry.delete(0, "end")
    urgent.set(False)
    hours.set(1)


def delete_task():
    selected = tasks.curselection()

    if selected:
        tasks.delete(selected[0])


# 1. Label
tk.Label(root, text="Task name").pack()

# 2. Entry
entry = tk.Entry(root, width=40)
entry.pack()

# 3. Checkbutton
urgent = tk.BooleanVar()
tk.Checkbutton(root, text="Urgent", variable=urgent).pack()

# 4. Frame
row = tk.Frame(root)
row.pack()

# 5. Radiobutton
category = tk.StringVar(value="Work")

for option in ["Work", "Personal", "Study"]:
    tk.Radiobutton(row, text=option, variable=category,
                   value=option).pack(side="left")

# 6. Scale
hours = tk.Scale(root, label="Hours", from_=1,
                 to=10, orient="horizontal")
hours.pack()

# 7. Button
tk.Button(root, text="Add Task", command=add_task).pack()

# 8. Listbox
box = tk.Frame(root)
box.pack()

tasks = tk.Listbox(box, width=45, height=6)
tasks.pack(side="left")

# 9. Scrollbar
scroll = tk.Scrollbar(box, command=tasks.yview)
scroll.pack(side="right", fill="y")
tasks.config(yscrollcommand=scroll.set)

tk.Button(root, text="Delete Selected",
          command=delete_task).pack()

# 10. Text
tk.Label(root, text="Quick notes").pack()
tk.Text(root, width=40, height=4).pack()

root.mainloop()