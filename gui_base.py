#No GenAI has been used in the creation of this code.
import core_module as cm
import tkinter as tk
from tkinter import ttk, messagebox

class Application(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.grid(sticky="nsew")
        self.books = cm.Load_Books()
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

        #Main buttons
        tk.Button(
            self, text="View Books", width=15,
            command=lambda: cm.View_Books(self.books)
        ).grid(row=1, column=0, padx=5, pady=10)
        tk.Button(
            self, text="Add Book", width=15,
            command=lambda: cm.Add_Book(self.books)
        ).grid(row=1, column=1, padx=5, pady=10)
        tk.Button(
            self, text="Search", width=15,
            command=lambda: cm.Search_Books(self, self.books)
        ).grid(row=1, column=2, padx=5, pady=10)
        tk.Button(
            self, text="Update Book", width=15,
            command=lambda: cm.Update_Book(self, self.books)
        ).grid(row=1, column=3, padx=5, pady=10)
        tk.Button(
            self, text="Remove Book", width=15,
            command=lambda: cm.Remove_Book(self.books)
        ).grid(row=1, column=4, padx=5, pady=10)
        tk.Button(
            self, text="Quit", width=15,
            command=self.quit
        ).grid(row=1, column=5, padx=5, pady=10)

        #Search field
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
            columns=cm.COLUMNS,
            show="headings"
        )
        for column in cm.COLUMNS:
            self.table.heading(column, text="Column")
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
        cm.View_Books(self.books)
        #self.quitButton = tk.Button(self, text="Quit", bg="light grey",
            #activebackground="white", command=self.quit, width=12)
        #self.quitButton.grid(row=0, column=10, sticky=tk.NE)
        #self.addButton = tk.Button(self, text="Add Book", bg="light grey",
            #activebackground="white", command=lambda: cm.Add_Book(self.books), width=12)
        #self.addButton.grid(row=2, column=0, sticky=tk.W)
        #self.viewButton = tk.Button(self, text="View Books", bg="light grey",
            #activebackground="white", command=lambda: cm.View_Books(self.books), width=12)
        #self.viewButton.grid(row=0, column=0, sticky=tk.NW)
        #self.searchButton = tk.Button(self, text="Search", bg="light grey",
            #ctivebackground="white", command=lambda: cm.Search_Books(self.books), width=12)
        #self.searchButton.grid(row=0, column=1, sticky=tk.NW)
        #self.updateButton = tk.Button(self, text="Update Book", bg="light grey",
            #activebackground="white", command=lambda: cm.Update_Book(self.books), width=12)
        #self.updateButton.grid(row=2, column=1, sticky=tk.W)
        #self.removeButton = tk.Button(self, text="Remove Book", bg="light grey",
            #activebackground="white", command=lambda: cm.Remove_Book(self.books), width=12)
        #self.removeButton.grid(row=2, column=2, sticky=tk.W)
        #self.saveButton = tk.Button(self, text="Save Changes", bg="light grey",
            #activebackground="white", command=lambda: cm.Save_Books(self.books), width=12)
        #self.saveButton.grid(row=0, column=2, sticky=tk.NW)

    def display_books(self, books):
        for item in self.table.get_children():
            self.table.delete(item)
        for _, book in books.iterrows():
            values = [
                "" if cm.pd.isna(book[column]) else str(book[column])
                for column in cm.COLUMNS
            ]
            self.table.insert("", tk.END, values=values)

    def view_books(self):
        self.books = cm.Load_Books()
        results = cm.View_Books(self.books)
        self.display_books(results)

    def book_form(self, window_title, existing_details=None):
        window = tk.Toplevel(self.master)
        window.title(window_title)
        window_geometry("450x550")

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
                if not cm.pd.isna(value):
                    entry.insert(0, str(value))
            entries[field] = entry
        result = {"details": None}

app = Application()
app.master.title("HOME LIBRARY MANAGEMENT SYSTEM")
app.mainloop()