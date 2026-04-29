from tkinter import *
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import os

FILE_NAME = "library.txt"

# ---------- FILE FUNCTIONS ----------
def read_books():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return file.readlines()

def write_books(books):
    with open(FILE_NAME, "w") as file:
        file.writelines(books)

# ---------- REFRESH TABLE ----------
def refresh_table():
    for row in tree.get_children():
        tree.delete(row)

    books = read_books()
    for book in books:
        data = book.strip().split(",")
        tree.insert("", END, values=data)

# ---------- ADD BOOK ----------
def add_book():
    book_id = entry_id.get()
    name = entry_name.get()
    author = entry_author.get()

    if book_id == "" or name == "" or author == "":
        messagebox.showwarning("Error", "All fields required")
        return

    books = read_books()
    for book in books:
        if book.split(",")[0] == book_id:
            messagebox.showerror("Error", "Book ID exists")
            return

    with open(FILE_NAME, "a") as file:
        file.write(f"{book_id},{name},{author},Available,None\n")

    refresh_table()
    clear_fields()
    messagebox.showinfo("Success", "Book Added")

# ---------- ISSUE BOOK ----------
def issue_book():
    book_id = entry_id.get()
    student = entry_student.get()

    if student == "":
        messagebox.showwarning("Error", "Enter Student Name")
        return

    books = read_books()
    new_books = []

    for book in books:
        data = book.strip().split(",")
        if data[0] == book_id:
            if data[3] == "Issued":
                messagebox.showerror("Error", "Already Issued")
                return
            data[3] = "Issued"
            data[4] = student
            book = ",".join(data) + "\n"
        new_books.append(book)

    write_books(new_books)
    refresh_table()
    clear_fields()
    messagebox.showinfo("Success", "Book Issued")

# ---------- RETURN BOOK ----------
def return_book():
    book_id = entry_id.get()
    books = read_books()
    new_books = []

    for book in books:
        data = book.strip().split(",")
        if data[0] == book_id:
            data[3] = "Available"
            data[4] = "None"
            book = ",".join(data) + "\n"
        new_books.append(book)

    write_books(new_books)
    refresh_table()
    clear_fields()
    messagebox.showinfo("Success", "Book Returned")

# ---------- DELETE BOOK ----------
def delete_book():
    book_id = entry_id.get()
    books = read_books()
    new_books = []

    for book in books:
        if book.split(",")[0] != book_id:
            new_books.append(book)

    write_books(new_books)
    refresh_table()
    clear_fields()
    messagebox.showinfo("Success", "Book Deleted")

# ---------- CLEAR ----------
def clear_fields():
    entry_id.delete(0, END)
    entry_name.delete(0, END)
    entry_author.delete(0, END)
    entry_student.delete(0, END)

# ---------- ROW SELECT ----------
def select_row(event):
    selected = tree.focus()
    data = tree.item(selected, "values")

    if data:
        entry_id.delete(0, END)
        entry_id.insert(0, data[0])

        entry_name.delete(0, END)
        entry_name.insert(0, data[1])

        entry_author.delete(0, END)
        entry_author.insert(0, data[2])

        entry_student.delete(0, END)
        entry_student.insert(0, data[4])

# ---------- GUI ----------
root = Tk()
root.title("Library Management System")
root.geometry("900x600")

# ---------- BACKGROUND ----------
bg_image = Image.open("background.jpg")
bg_image = bg_image.resize((900, 600))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ---------- MAIN FORM FRAME ----------
main_frame = Frame(root, bg="white")
main_frame.place(relx=0.5, rely=0.05, anchor="n")

Label(main_frame, text="Book ID", bg="white").grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_id = Entry(main_frame)
entry_id.grid(row=0, column=1)

Label(main_frame, text="Book Name", bg="white").grid(row=1, column=0, sticky="e")
entry_name = Entry(main_frame)
entry_name.grid(row=1, column=1)

Label(main_frame, text="Author", bg="white").grid(row=2, column=0, sticky="e")
entry_author = Entry(main_frame)
entry_author.grid(row=2, column=1)

Label(main_frame, text="Student Name", bg="white").grid(row=3, column=0, sticky="e")
entry_student = Entry(main_frame)
entry_student.grid(row=3, column=1)

Button(main_frame, text="Add Book", width=15, command=add_book)\
    .grid(row=4, column=0, pady=10)

Button(main_frame, text="Issue Book", width=15, command=issue_book)\
    .grid(row=4, column=1)

Button(main_frame, text="Return Book", width=15, command=return_book)\
    .grid(row=5, column=0)

Button(main_frame, text="Delete Book", width=15, command=delete_book)\
    .grid(row=5, column=1)

# ---------- TABLE FRAME ----------
table_frame = Frame(root, bg="white")
table_frame.place(relx=0.5, rely=0.45, anchor="n")

scroll_y = Scrollbar(table_frame, orient=VERTICAL)
scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)

columns = ("ID", "Name", "Author", "Status", "Student")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    yscrollcommand=scroll_y.set,
    xscrollcommand=scroll_x.set
)

scroll_y.config(command=tree.yview)
scroll_x.config(command=tree.xview)

scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.pack(side=BOTTOM, fill=X)
tree.pack()

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140)

tree.bind("<ButtonRelease-1>", select_row)

# ---------- START ----------
refresh_table()
root.mainloop()