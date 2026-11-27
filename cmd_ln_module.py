#No GenAI has been used in the development of this code.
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
            cm.View_Books(books)
        elif choice == "2":
            books = cm.Add_Book(books)
        elif choice == "3":
            cm.Search_Books(books)
        elif choice == "4":
            books = cm.Update_Book(books)
        elif choice == "5":
            books = cm.Remove_Book(books)
        elif choice == "6":
            print("Thank you for using the Home Library Management System!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()