#
#No GenAI has been used in the development of this code.
#
import boundary_core as bcm
import tkinter as tk
from tkinter import ttk, messagebox
import time

class Application(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.grid(sticky="nsew")
        start_load = time.time()
        self.books = bcm.Load_Books()
        end_load = time.time()
        print("Load Time Elapsed: %0.6f seconds." % (end_load-start_load))
        self.master.title("HOME LIBRARY MANAGEMENT SYSTEM")
        self.master.geometry("1100x600")
        self.createWidgets()

    def createWidgets(self):
        title = tk.Label(
            self,
            text="HOME LIBRARY MANAGEMENT SYSTEM",
            font=("Arial", 18, "bold")
        )
        title.grid(row=0, column=0, columnspan=6, pady=15)

        #Main buttons, seen above the table of books within the application.
        tk.Button(
            self, text="View Books", width=15,
            command=self.view_books
        ).grid(row=1, column=0, padx=5, pady=10)
        tk.Button(
            self, text="Add Book", width=15,
            command=self.add_book
        ).grid(row=1, column=1, padx=5, pady=10)
        tk.Button(
            self, text="Search", width=15,
            command=self.search_book
        ).grid(row=1, column=2, padx=5, pady=10)
        tk.Button(
            self, text="Update Book", width=15,
            command=self.update_book
        ).grid(row=1, column=3, padx=5, pady=10)
        tk.Button(
            self, text="Remove Book", width=15,
            command=self.remove_book
        ).grid(row=1, column=4, padx=5, pady=10)
        tk.Button(
            self, text="Quit", width=15,
            command=self.master.destroy
        ).grid(row=1, column=5, padx=5, pady=10)

        #Search field - a textbox to allow users to enter keywords.
        tk.Label(self, text="Search:").grid(
            row=2, column=0, sticky=tk.E, padx=5
        )
        self.search_entry = tk.Entry(self, width=35)
        self.search_entry.grid(
            row=2, column=1, columnspan=2, sticky=tk.W, padx=5
        )

        #Book display table
        table_frame = tk.Frame(self)
        table_frame.grid(
            row=3, column=0, columnspan=6,
            sticky="nsew", padx=10, pady=10
        )
        self.table = ttk.Treeview(
            table_frame,
            columns=bcm.COLUMNS,
            show="headings"
        )
        for column in bcm.COLUMNS:
            self.table.heading(column, text=column)
            self.table.column(column, width=120)
        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient=tk.VERTICAL,
            command=self.table.yview
        )
        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient=tk.HORIZONTAL,
            command=self.table.xview
        )
        self.table.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )
        self.table.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.time_label = tk.Label(
            self,
            text="Execution time will appear here",
            font=("Arial", 10)
        )
        self.time_label.grid(
            row=4, column=0, columnspan=6, pady=5
        )
        bcm.View_Books(self.books)

    def display_books(self, books):
        for item in self.table.get_children():
            self.table.delete(item)
        for _, book in books.iterrows():
            values = [
                "" if bcm.pd.isna(book[column]) else str(book[column])
                for column in bcm.COLUMNS
            ]
            self.table.insert("", tk.END, values=values)

#Links to the Load and View functions from the core module.
    def view_books(self):
        start = time.time()
        self.books = bcm.Load_Books()
        results = bcm.View_Books(self.books)
        self.display_books(results)
        end = time.time()
        elapsed = end-start
        self.time_label.config(
            text=f"View Books Time Elapsed: {elapsed:.6f} seconds."
        )

#This builds the pop-out form that will be used by the Add and Update functions to allow users to enter book details into the application.
    def book_form(self, window_title, existing_details=None):
        window = tk.Toplevel(self.master)
        window.title(window_title)
        window.geometry("450x550")

        fields = [
            "Title",
            "Author",
            "Format",
            "Box Set?",
            "Series Title",
            "Age",
            "Genre",
            "Location",
            "Last read /used",
            "By",
            "Comment"
        ]
        entries = {}

        for row_number, field in enumerate(fields):
            tk.Label(
                window,
                text=field
            ).grid(
                row=row_number,
                column=0,
                padx=10,
                pady=5,
                sticky=tk.W
            )
            entry = tk.Entry(window, width=35)
            entry.grid(
                row=row_number,
                column=1,
                padx=10,
                pady=5
            )
            if existing_details is not None:
                value = existing_details.get(field, "")
                if not bcm.pd.isna(value):
                    entry.insert(0, str(value))
            entries[field] = entry
        result = {"details": None}

        def save_details():
            result["details"] = {
                field: entry.get()
                for field, entry in entries.items()
            }
            window.destroy()

        def cancel_form():
            window.destroy()

        tk.Button(
            window,
            text="Save",
            command=save_details
        ).grid(row=len(fields), column=0, pady=15)

        tk.Button(
            window,
            text="Cancel",
            command=cancel_form
        ).grid(row=len(fields), column=1, pady=15)

        window.transient(self.master)
        window.grab_set()
        self.master.wait_window(window)

        return result["details"]

#Links back to the Add function from the core module, as well as using the form defined above,
# to allow users to create new entries into the application.
    def add_book(self):
        book_details = self.book_form("Add New Book")
        if book_details is not None:
            self.books = bcm.Add_Book(self.books, book_details)
            self.display_books(self.books)

            messagebox.showinfo(
                "Success",
                "Book added successfully."
            )

#Links to the search function in the core module, as well as the search textbox defined above.
    def search_book(self):
        start = time.process_time()
        search_term = self.search_entry.get()
        results = bcm.Search_Books(self.books, search_term)
        end = time.process_time()
        elapsed = end-start
        self.time_label.config(
            text=f"Search Time Elapsed: {elapsed:.6f} seconds."
        )
        self.display_books(results)
        if results.empty:
            messagebox.showinfo(
                "Search",
                "No books found."
            )

#Links back to the update function in the core module, as well as the book form defined above.
    def update_book(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning(
                "Update Book",
                "Please select a book to update."
            )
            return

        values = self.table.item(selected[0], "values")
        book_id = values[0]

        matches = self.books[
            self.books["Book ID"].astype(str) == str(book_id)
        ]
        if matches.empty:
            messagebox.showerror("Error", "Book not found.")
            return

        existing_details = matches.iloc[0].to_dict()

        updated_details = self.book_form(
            "Update Book",
            existing_details
        )
        if updated_details is not None:
            self.books = bcm.Update_Book(
                self.books,
                book_id,
                updated_details
            )
            self.display_books(self.books)
            messagebox.showinfo(
                "Success",
                "Book updated successfully."
            )

#Remove function linking back to the Remove function in the core module, to allow users to remove entries no longer needed.
    def remove_book(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning(
                "Remove Book",
                "Please select a book to remove."
            )
            return

        values = self.table.item(selected[0], "values")
        book_id = values[0]

        confirm = messagebox.askyesno(
            "Confirm Removal",
            "Are you sure you want to remove this book?"
        )
        if confirm:
            self.books = bcm.Remove_Book(self.books, book_id)
            self.display_books(self.books)
            messagebox.showinfo(
                "Success",
                "Book removed successfully."
            )

#Runs the GUI application.
root = tk.Tk()
app = Application(master=root)
root.mainloop()