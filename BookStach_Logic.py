import tkinter as tk
from tkinter import messagebox


class LibrarySystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("600x500")

        self.main_container = tk.Frame(self.root)
        self.main_container.pack(fill="both", expand=True)

        self.frames = {}

        for F in (MainMenu, BookSubsystem, AddBook, EditBookID,
                  BorrowedSubsystem, AddBorrowedBook, EditBorrowPeriod, ComputeFees):
            frame_name = F.__name__
            frame = F(parent=self.main_container, controller=self)
            self.frames[frame_name] = frame
            frame.place(relwidth=1, relheight=1)

        self.show_frame("MainMenu")

    def show_frame(self, frame_name):
        frame = self.frames[frame_name]
        frame.tkraise()

    def exit_app(self):
        self.root.quit()

class MainMenu(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Library Management System", font=("Arial", 18, "bold")).place(x=150, y=50)

        tk.Button(self, text="Book Sub-system", width=25, height=2,
                  command=lambda: controller.show_frame("BookSubsystem")).place(x=200, y=150)

        tk.Button(self, text="Borrowed Book Sub-system", width=25, height=2,
                  command=lambda: controller.show_frame("BorrowedSubsystem")).place(x=200, y=220)

        tk.Button(self, text="Exit System", width=25, height=2, bg="red", fg="white",
                  command=controller.exit_app).place(x=200, y=290)

class BookSubsystem(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Book Sub-system", font=("Arial", 16, "bold")).place(x=220, y=20)

        self.txt_area = tk.Text(self, width=60, height=10)
        self.txt_area.place(x=55, y=60)

        tk.Button(self, text="Add New Book", width=20, command=lambda: controller.show_frame("AddBook")).place(x=50,
                                                                                                               y=250)
        tk.Button(self, text="Display Book Details", width=20, command=self.display_msg).place(x=220, y=250)
        tk.Button(self, text="Edit Book ID", width=20, command=lambda: controller.show_frame("EditBookID")).place(x=390,
                                                                                                                  y=250)

        tk.Button(self, text="Back to Main Menu", width=20, command=lambda: controller.show_frame("MainMenu")).place(
            x=220, y=300)
        tk.Button(self, text="Exit", width=10, bg="red", command=controller.exit_app).place(x=255, y=350)

    def display_msg(self):
        self.txt_area.insert(tk.END, "Displaying Book Details...\n(Stored records would appear here)\n")

class AddBook(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Add New Book", font=("Arial", 14, "bold")).place(x=230, y=20)

        labels = ["Book Title:", "Author Name:", "Publisher:", "Price:", "Year:", "Category:"]
        self.entries = []
        for i, text in enumerate(labels):
            tk.Label(self, text=text).place(x=100, y=70 + (i * 40))
            ent = tk.Entry(self, width=30)
            ent.place(x=250, y=70 + (i * 40))
            self.entries.append(ent)

        tk.Button(self, text="Submit", width=10, command=self.submit_data).place(x=150, y=350)
        tk.Button(self, text="Clear", width=10, command=self.clear_fields).place(x=250, y=350)
        tk.Button(self, text="Back", width=10, command=lambda: controller.show_frame("BookSubsystem")).place(x=350,
                                                                                                             y=350)

    def submit_data(self):
        messagebox.showinfo("Success", "Book Added Successfully!")
        self.clear_fields()

    def clear_fields(self):
        for ent in self.entries:
            ent.delete(0, tk.END)

class EditBookID(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Edit Book ID", font=("Arial", 14, "bold")).place(x=230, y=50)

        tk.Label(self, text="New Book ID:").place(x=150, y=120)
        self.ent_id = tk.Entry(self, width=25)
        self.ent_id.place(x=260, y=120)

        tk.Button(self, text="Submit", width=10, command=self.update_id).place(x=150, y=200)
        tk.Button(self, text="Clear", width=10, command=lambda: self.ent_id.delete(0, tk.END)).place(x=250, y=200)
        tk.Button(self, text="Back", width=10, command=lambda: controller.show_frame("BookSubsystem")).place(x=350,
                                                                                                             y=200)

    def update_id(self):
        messagebox.showinfo("Update", f"ID Updated to: {self.ent_id.get()}")

class BorrowedSubsystem(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Borrowed Book Sub-system", font=("Arial", 16, "bold")).place(x=170, y=20)

        self.txt_display = tk.Text(self, width=65, height=8)
        self.txt_display.place(x=40, y=60)

        tk.Button(self, text="Add Borrowed Book", width=22,
                  command=lambda: controller.show_frame("AddBorrowedBook")).place(x=50, y=220)
        tk.Button(self, text="Display Borrowed Details", width=22, command=self.show_details).place(x=330, y=220)
        tk.Button(self, text="Edit Borrowing Period", width=22,
                  command=lambda: controller.show_frame("EditBorrowPeriod")).place(x=50, y=270)
        tk.Button(self, text="Compute Late Fees", width=22, command=lambda: controller.show_frame("ComputeFees")).place(
            x=330, y=270)

        tk.Button(self, text="Back to Main Menu", width=22, command=lambda: controller.show_frame("MainMenu")).place(
            x=190, y=320)
        tk.Button(self, text="Exit", width=10, bg="red", command=controller.exit_app).place(x=245, y=370)

    def show_details(self):
        self.txt_display.insert(tk.END, "Checking Borrower and Book Details...\n")

class AddBorrowedBook(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Add Borrowed Book", font=("Arial", 14, "bold")).place(x=210, y=10)

        fields = ["Book Title:", "Author Name:", "Publisher:", "Borrower Name:",
                  "Borrow Date:", "Return Date:", "Period:", "Overdue Days:", "Fee/Day:"]
        self.entries = []
        for i, text in enumerate(fields):
            tk.Label(self, text=text).place(x=80, y=50 + (i * 35))
            ent = tk.Entry(self, width=30)
            ent.place(x=250, y=50 + (i * 35))
            self.entries.append(ent)

        tk.Button(self, text="Submit", width=10,
                  command=lambda: messagebox.showinfo("Saved", "Borrowed Record Saved")).place(x=150, y=380)
        tk.Button(self, text="Clear", width=10, command=self.clear_all).place(x=250, y=380)
        tk.Button(self, text="Back", width=10, command=lambda: controller.show_frame("BorrowedSubsystem")).place(x=350,
                                                                                                                 y=380)

    def clear_all(self):
        for e in self.entries: e.delete(0, tk.END)

class EditBorrowPeriod(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Edit Borrowing Period", font=("Arial", 14, "bold")).place(x=200, y=50)
        tk.Label(self, text="New Period (Days):").place(x=130, y=130)
        self.ent_period = tk.Entry(self, width=20)
        self.ent_period.place(x=270, y=130)

        tk.Button(self, text="Submit", width=10, command=lambda: messagebox.showinfo("Update", "Period Updated")).place(
            x=150, y=220)
        tk.Button(self, text="Clear", width=10, command=lambda: self.ent_period.delete(0, tk.END)).place(x=250, y=220)
        tk.Button(self, text="Back", width=10, command=lambda: controller.show_frame("BorrowedSubsystem")).place(x=350,
                                                                                                                 y=220)


# --- 8. Compute Late Fees Screen ---
class ComputeFees(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)

        tk.Label(self, text="Compute Late Fees", font=("Arial", 14, "bold")).place(x=210, y=50)

        tk.Label(self, text="Overdue Days:").place(x=150, y=120)
        self.ent_days = tk.Entry(self)
        self.ent_days.place(x=280, y=120)

        tk.Label(self, text="Late Fee Per Day:").place(x=150, y=170)
        self.ent_rate = tk.Entry(self)
        self.ent_rate.place(x=280, y=170)

        tk.Button(self, text="Compute", width=10, command=self.calculate).place(x=150, y=250)
        tk.Button(self, text="Clear", width=10, command=self.clear).place(x=250, y=250)
        tk.Button(self, text="Back", width=10, command=lambda: controller.show_frame("BorrowedSubsystem")).place(x=350,
                                                                                                                 y=250)

    def calculate(self):
        try:
            total = int(self.ent_days.get()) * float(self.ent_rate.get())
            messagebox.showinfo("Result", f"Total Late Fees: ${total:.2f}")
        except:
            messagebox.showerror("Error", "Please enter valid numbers")

    def clear(self):
        self.ent_days.delete(0, tk.END)
        self.ent_rate.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = LibrarySystem(root)
    root.mainloop()