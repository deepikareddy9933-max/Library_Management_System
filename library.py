import os

BOOKS_FILE = "books.txt"
ISSUED_FILE = "issued_books.txt"

# Create files if they do not exist
if not os.path.exists(BOOKS_FILE):
    open(BOOKS_FILE, "w").close()

if not os.path.exists(ISSUED_FILE):
    open(ISSUED_FILE, "w").close()


def add_book():
    book = input("Enter Book Name: ")

    with open(BOOKS_FILE, "a") as file:
        file.write(book + "\n")

    print("Book Added Successfully!")


def view_books():
    print("\nAvailable Books:")

    with open(BOOKS_FILE, "r") as file:
        books = file.readlines()

    if len(books) == 0:
        print("No Books Available.")
    else:
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book.strip()}")


def search_book():
    keyword = input("Enter Book Name to Search: ").lower()

    with open(BOOKS_FILE, "r") as file:
        books = file.readlines()

    found = False

    for book in books:
        if keyword in book.lower():
            print("Book Found:", book.strip())
            found = True

    if not found:
        print("Book Not Found!")


def issue_book():
    book_name = input("Enter Book Name to Issue: ")

    with open(BOOKS_FILE, "r") as file:
        books = file.readlines()

    available_books = []
    found = False

    for book in books:
        if book.strip().lower() == book_name.lower():
            found = True
        else:
            available_books.append(book)

    if found:
        with open(BOOKS_FILE, "w") as file:
            file.writelines(available_books)

        with open(ISSUED_FILE, "a") as file:
            file.write(book_name + "\n")

        print("Book Issued Successfully!")
    else:
        print("Book Not Available!")


def return_book():
    book_name = input("Enter Book Name to Return: ")

    with open(ISSUED_FILE, "r") as file:
        issued_books = file.readlines()

    remaining_books = []
    found = False

    for book in issued_books:
        if book.strip().lower() == book_name.lower():
            found = True
        else:
            remaining_books.append(book)

    if found:
        with open(ISSUED_FILE, "w") as file:
            file.writelines(remaining_books)

        with open(BOOKS_FILE, "a") as file:
            file.write(book_name + "\n")

        print("Book Returned Successfully!")
    else:
        print("Book Was Not Issued!")


while True:
    print("\n========== Library Management System ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        print("Thank You for Using Library Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")