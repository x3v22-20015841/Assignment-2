#No GenAI has been used in the creation of this code.
import core_module as cm
import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master=None):
        tk.Frame.__init__(self, master)
        self.grid()
        self.books = cm.Load_Books()
        self.createWidgets()
        self.yscroll = tk.Scrollbar(orient=tk.VERTICAL,
            activebackground="cyan", bg="light blue")

    def createWidgets(self):
        self.quitButton = tk.Button(self, text="Quit", bg="light grey",
            activebackground="white", command=self.quit, width=12)
        self.quitButton.grid(row=0, column=10, sticky=tk.NE)
        self.addButton = tk.Button(self, text="Add Book", bg="light grey",
            activebackground="white", command=lambda: cm.Add_Book(self.books), width=12)
        self.addButton.grid(row=2, column=0, sticky=tk.W)
        self.viewButton = tk.Button(self, text="View Books", bg="light grey",
            activebackground="white", command=lambda: cm.View_Books(self.books), width=12)
        self.viewButton.grid(row=0, column=0, sticky=tk.NW)
        self.searchButton = tk.Button(self, text="Search", bg="light grey",
            activebackground="white", command=lambda: cm.Search_Books(self.books), width=12)
        self.searchButton.grid(row=0, column=1, sticky=tk.NW)
        self.updateButton = tk.Button(self, text="Update Book", bg="light grey",
            activebackground="white", command=lambda: cm.Update_Book(self.books), width=12)
        self.updateButton.grid(row=2, column=1, sticky=tk.W)
        self.removeButton = tk.Button(self, text="Remove Book", bg="light grey",
            activebackground="white", command=lambda: cm.Remove_Book(self.books), width=12)
        self.removeButton.grid(row=2, column=2, sticky=tk.W)
        self.saveButton = tk.Button(self, text="Save Changes", bg="light grey",
            activebackground="white", command=lambda: cm.Save_Books(self.books), width=12)
        self.saveButton.grid(row=0, column=2, sticky=tk.NW)

app = Application()
app.master.title("HOME LIBRARY MANAGEMENT SYSTEM")
app.mainloop()