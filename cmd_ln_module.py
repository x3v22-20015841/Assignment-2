import core_module

def main():
    books = Load_Books()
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
        choice = input("Please select as option: ")
        if choice == "1":
            View_Books(books)
        elif choice == "2":
            books = Add_Book(books)
        elif choice == "3":
            Search_Book(books)
        elif choice == "4":
            books = Update_Book(books)
        elif choice == "5":
            books = Remove_Book(books)
        elif choice == "6":
            print("Thank you for using the Home Library Management System!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()