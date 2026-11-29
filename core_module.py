#
#No GenAI has been used in the development of this code.
#
import pandas as pd
import os
import uuid

Inventory = "C:/Users/Student/OneDrive - University of Keele/PGT/Sem 1 Assignments/Programming and Software Engineering/Assignment-2/Book Inventory.xlsx"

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

    Save_Books(books)
    return books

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
    return books[matches].copy()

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

def Remove_Book(books, book_id):
    books = books[books["Book ID"].astype(str) != str(book_id)].copy()

    Save_Books(books)
    return books