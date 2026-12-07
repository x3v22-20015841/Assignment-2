#
#No GenAI has been used in the development of this code.
#
import pandas as pd
import os
import uuid

#Here, the Inventory refers to the Book Inventory file within this repository, but this file path can be replaced with any blank excel file,
# or a user's personal pre-existing Book Inventory file.
Inventory = "C:/Users/Student/OneDrive - University of Keele/PGT/Sem 1 Assignments/Programming and Software Engineering/Assignment-2/Boundary Inventory.xlsx"

#List of Column Headers from Inventory file to prevent unneccessary retyping within function defining
COLUMNS = [
    "Book ID",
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

#Load, Save and View functions, covering the basis of the application's needs.
#Pandas library used to pair the original excel file with the application.
def Load_Books():
    if os.path.exists(Inventory):
        books = pd.read_excel(Inventory)
        for column in COLUMNS:
            if column not in books.columns:
                books[column] = ""
        return books[COLUMNS]
    return pd.DataFrame(columns=COLUMNS)

def Save_Books(books):
    books.to_excel(Inventory, index=False)

def View_Books(books):
    return books.copy()

#Add books function written with a dictionary data structure to ensure new data is paired with the right columns in Inventory file.
#Add books function uses UUID Python library to generate unique IDs for books within the Inventory file.
def Add_Book(books, book_details):
    new_book = {
        "Book ID": str(uuid.uuid4()),
        "Title": book_details.get("Title", ""),
        "Author": book_details.get("Author", ""),
        "Format": book_details.get("Format", ""),
        "Box Set?": book_details.get("Box Set?", ""),
        "Series Title": book_details.get("Series Title", ""),
        "Age": book_details.get("Age", ""),
        "Genre": book_details.get("Genre", ""),
        "Location": book_details.get("Location", ""),
        "Last read /used": book_details.get("Last read /used", ""),
        "By": book_details.get("By", ""),
        "Comment": book_details.get("Comment", "")
    }
    new_book = pd.DataFrame([new_book])
    books = pd.concat([books, new_book], ignore_index=True)
#Save books here calls back to the original function above, ensuring that new books are permanently added to the Inventory file.
    Save_Books(books)
    return books

#Search function searches across all searchable columns (listed below) to find keywords entered.
def Search_Books(books, search_term):
    search_columns = [
        "Book ID",
        "Title",
        "Author",
        "Series Title"
    ]
    
    matches = pd.Series(False, index=books.index)

    for column in search_columns:
        matches = matches | books[column].astype(str).str.contains(
            search_term,
            case=False,
            na=False,
            regex=False
        )
    return books[matches].copy() #Returns a copy of the original file including specifically the entries with matching details.

#Update book function allows the user to edit the details of a specific book if there is a correction to be made in any of the columns.
def Update_Book(books, book_id, updated_details):
    matches = books[books["Book ID"].astype(str) == str(book_id)]
    if matches.empty:
        return books
    
    index = matches.index[0]

    for column in COLUMNS:
        if column != "Book ID" and column in updated_details:
            books.loc[index, column] = updated_details[column]

    Save_Books(books)
    return books

#Using the unique IDs generated in the add book function, the user can remove books from the Inventory that are no longer owned.
def Remove_Book(books, book_id):
    books = books[books["Book ID"].astype(str) != str(book_id)].copy()

    Save_Books(books)
    return books

#The below is to test the time View Books takes to run.
import time

start = time.time()
Load_Books()
end = time.time()
print("Time elapsed: %0.3f seconds." % (end-start))