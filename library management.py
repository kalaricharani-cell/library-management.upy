# Library Management System

library = []

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = {
        "Book ID": book_id,
        "Title": title,
        "Author": author
    }

    library.append(book)
    print("Book added successfully!")

def view_books():
    if not library:
        print("No books available.")
    else:
        print("\n--- Library Books ---")
        for book in library:
            print(f"Book ID: {book['Book ID']}")
            print(f"Title: {book['Title']}")
            print(f"Author: {book['Author']}")
            print("-" * 20)

def search_book():
    title = input("Enter book title to search: ")
    found = False

    for book in library:
        if book["Title"].lower() == title.lower():
            print("\nBook Found:")
            print(f"Book ID: {book['Book ID']}")
            print(f"Title: {book['Title']}")
            print(f"Author: {book['Author']}")
            found = True
            break

    if not found:
        print("Book not found.")

def delete_book():
    book_id = input("Enter Book ID to delete: ")

    for book in library:
        if book["Book ID"] == book_id:
            library.remove(book)
            print("Book deleted successfully!")
            return

    print("Book not found.")

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        delete_book()
    elif choice == "5":
        print("Thank you for using the Library Management System!")
        break
    else:
        print("Invalid choice! Please try again.")