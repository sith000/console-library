from src.library.book import Book
from src.library.library import Library
from src.library.storage import JsonStorage

library = Library()

while True:
    print(f'1. Add Book\n2. Remove Book\n3. List Books\n4. Save Library\n5. Load Library\n6. Exit\n7. Mark Book as Borrowed\n8. Mark Book as Returned')
    choice = input("Enter your choice: ")
      
    if choice == '1':
        title = input("Enter book title: ")
        author = input("Enter book author: ")
        borrowed_status = input("Is the book borrowed? (yes/no): ").strip().lower()
        borrowed = borrowed_status == 'yes'
        book = Book(title, author, borrowed = borrowed)
        library.add_book(book)
        print(f"Book added: {book}")

    if choice == '2':
        title = input("Enter book title to remove: ")
        library.remove_book(title)

    if choice == '3':
        books = library.get_books()
        if not books:
            print("No books in the library.")
        else:
            for book in books:
                print(f"Title: {book.title}, Author: {book.author}, Borrowed: {'Yes' if book.borrowed else 'No'}")

    if choice == '4':
        filename = input("Enter filename to save library: ")
        storage = JsonStorage(filename)
        library.save(storage)
        print(f"Library saved to {filename}.")

    if choice == '5':
        filename = input("Enter filename to load library: ")
        storage = JsonStorage(filename)
        library.load(storage)
        print(f"Library loaded from {filename}.")

    if choice == '6':
        print("Exiting...")
        break

    if choice == '7':
        title = input("Enter book title to mark as borrowed: ")
        book = library.find_book(title)
        if book:
            book.borrow()
        else:
            print(f"Book with title '{title}' not found.")

    if choice == "8":
        title = input("Enter book title to mark as returned: ")
        book = library.find_book(title)
        if book:
            book.return_book()
        else:
            print(f"Book with title '{title}' not found.")

        

