from abc import ABC, abstractmethod
import csv
import json

class Storage(ABC):

    @abstractmethod
    def save(self, books):
        pass

    @abstractmethod
    def load(self):
        pass

class JsonStorage(Storage):

    def save(self, books) -> None:
        with open('books.json', 'w') as f:
            json.dump(books, f)

    def load(self) -> list["library"]:
        with open('books.json', 'r') as f:
            return json.load(f)

class CsvStorage(Storage):

    def save(self, books) -> None:
        with open("books.csv", "w", newline = "") as f:
            writer = csv.writer(f)
            writer.writerow(["Title", "Author", "Year"])
            for book in books:
                writer.writerow([book.title, book.author, book.year])

    def load(self) -> list["library"]:
        with open("books.csv", "r") as f:
            reader = csv.reader(f)
            next(reader)  # Skip header row
            books = []
            for row in reader:
                title, author, year = row
                books.append({"title": title, "author": author, "year": year})
            return books
