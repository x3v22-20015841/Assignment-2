#No GenAI has been used in the development of this code.
import core_module as cm
import tkinter as tk

class Application(tk.Frame):
    def __init__(self, master=None):
        tk.Frame.__init__(self, master)
        self.grid()
        cm.Load_Books()
        self.createWidgets()

    def createWidgets(self):
        self.quitButton = tk.Button(self, text="Quit",
            command=self.quit, width=12)
        self.quitButton.grid(row=0, column=10, sticky=tk.NE)
        self.addButton = tk.Button(self, text="Add Book",
            command=cm.Add_Book, width=12)
        self.addButton.grid(row=2, column=0, sticky=tk.W)
        self.viewButton = tk.Button(self, text="View Books",
            command=cm.View_Books, width=12)
        self.viewButton.grid(row=1, column=0, sticky=tk.W)
        self.searchButton = tk.Button(self, text="Search",
            command=cm.Search_Books, width=12)
        self.searchButton.grid(row=1, column=1, sticky=tk.W)
        self.updateButton = tk.Button(self, text="Update Book",
            command=cm.Update_Book, width=12)
        self.updateButton.grid(row=2, column=1, sticky=tk.W)
        self.removeButton = tk.Button(self, text="Remove Book",
            command=cm.Remove_Book, width=12)
        self.removeButton.grid(row=2, column=2, sticky=tk.W)
        self.saveButton = tk.Button(self, text="Save Changes",
            command=cm.Save_Books, width=12)
        self.saveButton.grid(row=1, column=2, sticky=tk.W)

app = Application()
app.master.title("HOME LIBRARY MANAGEMENT SYSTEM")
app.mainloop()