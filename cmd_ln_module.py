#
#No GenAI has been used in the development of this code.
#
import core_module as cm

def main():
    books = cm.Load_Books()
    while True:
        print("\n====================================")
        print("  HOME LIBRARY MANAGEMENT SYSTEM")
        print("====================================")
        print("1. View All Books")
        print("2. Add a New Book")
        print("3. Search for a Book")
        print("4. Update a Book")
        print("5. Remove a Book")
        print("6. Exit")
        print("====================================")
        choice = input("Please select an option: ")
        if choice == "1":
            results = cm.View_Books(books)
            print(results.to_string(index=False))
        elif choice == "2":
            book_details = {
                "Title": input("Enter Book Title: "),
                "Author": input("Enter Author Name: "),
                "Format": input("Enter Book Format (Hardback, Paperback, Boardbook, etc): "),
                "Box Set?": input("If Book is part of a Box Set, enter 'Y': "),
                "Series Title": input("If Book is part of a series, enter the Series Title: "),
                "Age": input("Enter Age-Group Book aimed at: "),
                "Genre": input("Enter Book Genre: "),
                "Location": input("Enter Book Location: "),
                "Last read /used": input("When was Book last read (Year)?: "),
                "By": input("Who read Book last?: "),
                "Comment": input("Any additional comments?: ")
            }
            books = cm.Add_Book(books, book_details)
            print("\nBook added successfully.")
        elif choice == "3":
            search_term = input("Enter book ID, title, author or series title: ")
            results = cm.Search_Books(books, search_term)
            if results.empty:
                print("\nNo books found.")
            else:
                print(results.to_string(index=False))
        elif choice == "4":
            book_id = input("Enter Book ID to update: ")
            if book_id not in books["Book ID"].astype(str).values:
                print("\nBook not found.")
            else:
                updated_details = {
                    "Title": input("Enter corrected title: "),
                    "Author": input("Enter corrected author: "),
                    "Format": input("Enter corrected format: "),
                    "Box Set?": input("Enter 'Y' if book is in a box set: "),
                    "Series Title": input("Enter corrected series title: "),
                    "Age": input("Enter corrected age-group: "),
                    "Genre": input("Enter corrected main genre: "),
                    "Location": input("Enter updated location: "),
                    "Last read /used": input("What year was the book last read in?: "),
                    "By": input("Who read the book last?: "),
                    "Comment": input("Any additional comments?: ")
                }
                books = cm.Update_Book(books, book_id, updated_details)
                print("\nBook updated successfully.")
        elif choice == "5":
            book_id = input("Enter Book ID to remove: ")
            if book_id not in books["Book ID"].astype(str).values:
                print("\nBook not found.")
            else:
                books = cm.Remove_Book(books, book_id)
                print("Book removed successfully.")
        elif choice == "6":
            print("Thank you for using the Home Library Management System!")
            break
        else:
            print("\nInvalid option. Please try again.")

if __name__ == "__main__":
    main()