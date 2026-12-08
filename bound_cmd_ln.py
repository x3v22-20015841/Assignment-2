#
#No GenAI has been used in the development of this code.
#
import boundary_core as bcm
import time

#Overall function to allow the text-based application to run within the command line,
# printing the below menu as a list and giving the user the choice of which option to use.
#Options must be selected using their corresponding number, as expressed through the if/elif/else statements.
def main():
    start_load = time.time()
    books = bcm.Load_Books()
    end_load = time.time()
    print("Load Time Elapsed: %0.6f seconds." % (end_load-start_load))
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
            #returns all of the books within the Inventory file linked through the core module.
            start = time.time()
            results = bcm.View_Books(books)
            print(results.to_string(index=False))
            end = time.time()
            print("View Books Time Elapsed: %0.6f seconds." % (end-start))
        elif choice == "2":
            #allows the user to create a new book entry into the Inventory file. A unique ID is automatically generated for the new entry.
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
            books = bcm.Add_Book(books, book_details)
            print("\nBook added successfully.")
        elif choice == "3":
            #a search function to allow the user to search the Inventory file and return specific book entries.
            start = time.process_time()
            search_term = input("Enter book ID, title, author or series title: ")
            results = bcm.Search_Books(books, search_term)
            if results.empty:
                print("\nNo books found.")
            else:
                print(results.to_string(index=False))
            end = time.process_time()
            print("Search Time Elapsed: %0.6f seconds." % (end-start))
        elif choice == "4":
            #links to the update function outlined in the core module, to allow the user to update a book's details.
            #searchable through the book's unique ID specifically, to prevent amending details to a similarly titled book.
            book_id = input("Enter Book ID to update: ")
            if book_id not in books["Book ID"].astype(str).values:
                print("\nBook not found.")
            else:
                #correct details must be re-inputted during this process, or those details will be deleted from the entry.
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
                books = bcm.Update_Book(books, book_id, updated_details)
                print("\nBook updated successfully.")
        elif choice == "5":
            #allows the user to remove a book entry from the Inventory when it is no longer needed in the file.
            book_id = input("Enter Book ID to remove: ")
            if book_id not in books["Book ID"].astype(str).values:
                print("\nBook not found.")
            else:
                books = bcm.Remove_Book(books, book_id)
                print("Book removed successfully.")
        elif choice == "6":
            #closes the application, but not the command line itself.
            print("Thank you for using the Home Library Management System!")
            break
        else:
            print("\nInvalid option. Please try again.")

#The below allows the function defined above to run.
if __name__ == "__main__":
    main()