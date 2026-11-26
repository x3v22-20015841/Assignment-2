import random
import pandas as pd
import os
import uuid

Inventory = "C:/Users/Student/OneDrive - University of Keele/PGT/Sem 1 Assignments/Programming and Software Engineering/Assignment-2/Book Inventory.xlsx"
new_id = [str(uuid.uuid4()) for _ in range(1)]

def Load_Books():
    if os.path.exists(Inventory):
        return pd.read_excel(Inventory)
    return pd.DataFrame(
            columns=["Book ID", "Title", "Author", "Format", "Box Set?", "Series Title",
                     "Age", "Genre", "Location", "Last read/used", "By", "Comment"]
        )

def Save_Books(books):
    books.to_excel(Inventory, index=False)

def View_Books(books):
    print("\nAll Books")
    print(books.to_string(index=False))

def Add_Book(books):
    #if new_id not in books["Book ID"].astype(str).values:
        #new_book_id = print("New Book ID: ", new_id)
    new_book_id = str(uuid.uuid4())
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    format = input("Enter Book Format (Hardback, Paperback, Boardbook, etc): ")
    box_set = input("If Book is part of a Box Set, enter 'Y': ")
    series_title = input("If Book is part of a series, enter the Series Title: ")
    age = input("Enter Age Book aimed at: ")
    genre = input("Enter Book Genre: ")
    location = input("Enter Book Location: ")
    last_read = input("When was Book last read (Year)?: ")
    last_read_by = input("Who read Book last?: ")
    comment = input("Any additional comments?: ")

    new_book = pd.DataFrame([{
        "Book ID": new_book_id,
        "Title": title,
        "Author": author,
        "Format": format,
        "Box Set?": box_set,
        "Series Title": series_title,
        "Age": age,
        "Genre": genre,
        "Location": location,
        "Last read/used": last_read,
        "By": last_read_by,
        "Comment": comment
    }])
    books = pd.concat([books, new_book], ignore_index=True)
    Save_Books(books)
    print("Book added successfully.")
    return books

def Search_Books(books):
    search = input("Enter book ID, title or author: ")
    results = books[
        books["Book ID"].astype(str).str.contains(search, case=False, na=False) |
        books["Title"].astype(str).str.contains(search, case=False, na=False) |
        books["Author"].astype(str).str.contains(search, case=False, na=False)
    ]
    if results.empty:
        print("No books found.")
    else:
        print(results.to_string(index=False))

def Update_Book(books):
    book_id = input("Enter Book ID to update: ")
    matches = books[books["Book ID"].astype(str) == book_id]
    if matches.empty:
        print("Book not found.")
        return books
    index = matches.index[0]
    title = input("Enter new title: ")
    author = input("Enter new author: ")
    format = input("Enter corrected format: ")
    box_set = input("Is book in a box set?: ")
    series_title = input("Enter new series title: ")
    age = input("Enter new age: ")
    genre = input("Enter new genre: ")
    location = input("Enter new location: ")
    last_read = input("What year was the book last read in?: ")
    last_read_by = input("Who read the book last?: ")
    comment = input("Any additional comments?: ")

    books.loc[index, "Book ID"] = book_id
    books.loc[index, "Title"] = title
    books.loc[index, "Author"] = author
    books.loc[index, "Format"] = format
    books.loc[index, "Box Set?"] = box_set
    books.loc[index, "Series Title"] = series_title
    books.loc[index, "Age"] = age
    books.loc[index, "Genre"] = genre
    books.loc[index, "Location"] = location
    books.loc[index, "Last read/used"] = last_read  #For some reason, update is having a problem here, upon trying to save the update
    books.loc[index, "By"] = last_read_by
    books.loc[index, "Comment"] = comment

    Save_Books(books)
    print("Book updated successfully.")
    return books

def Remove_Book(books):
    book_id = input("Enter Book ID to remove: ")
    if book_id not in books["Book ID"].astype(str).values:
        print("Book not found.")
        return books
    books = books[books["Book ID"].astype(str) != book_id]
    Save_Books(books)
    print("Book removed successfully.")
    return books