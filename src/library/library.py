from src.Library.book.py import Book

class Library:
    def __init__(self):
        self.books = []

    def find_book(self, title: str):
            for book in self.library.get_books():
                if book.title == title:
                    return book
            return None

    def add_book(self, book: Book):
        self.books.append(book)

    def remove_book(self, title: str):
        book_to_remove = None
        for book in self.books:
            if book.title == title:
                book_to_remove = book
                break
        if book_to_remove:
            self.books.remove(book_to_remove)
        else:
            return None

    def get_books(self):
        return self.books

    def save(self, storage):
        data = [book.to_dict() for book in self.books]
        storage.save(data)

    def load(self, storage):
        data = storage.load()
        self.books = [Book.from_dict(book_data) for book_data in data]