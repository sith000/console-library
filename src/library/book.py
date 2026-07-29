from dataclasses import dataclass

@dataclass 
class Book:
    title: str
    author: str
    borrowed: bool = False

    def borrow(self):
        if self.borrowed:
            return False
        self.borrowed = True
        return True

    def return_book(self):
        if not self.borrowed:
            return False
        self.borrowed = True
        return True

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "author": self.author,
            "borrowed": self.borrowed
        }
    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        return cls(
            title = data.get("title", ""),
            author = data.get("author", ""),
            borrowed = data.get("borrowed", False)
        )
    __str__ = lambda self: f"Book(title='{self.title}', author='{self.author}', borrowed={self.borrowed})"
