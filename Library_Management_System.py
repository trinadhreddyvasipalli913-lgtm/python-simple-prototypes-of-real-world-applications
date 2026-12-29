
from abc import ABC, abstractmethod


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._available = True

    @property
    def available(self):
        return self._available


class User(ABC):
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id

    @abstractmethod
    def borrowing_limit(self):
        pass


class Student(User):
    def borrowing_limit(self):
        return 2


class Teacher(User):
    def borrowing_limit(self):
        return 5


class Library:
    def __init__(self):
        self.books = []
        self.borrowed = {}

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, user, book):
        user_books = self.borrowed.get(user.user_id, [])

        if book not in self.books:
            print("Book does not belong to this library")
            return

        if not book._available:
            print("Book is already borrowed")
            return

        if len(user_books) >= user.borrowing_limit():
            print("Borrowing limit reached")
            return

        book._available = False
        user_books.append(book)
        self.borrowed[user.user_id] = user_books

        print(user.name, "borrowed", book.title)

    def return_book(self, user, book):
        user_books = self.borrowed.get(user.user_id, [])

        if book in user_books:
            user_books.remove(book)
            book._available = True
            print(user.name, "returned", book.title)
        else:
            print("This user has not borrowed this book")

    def display_books(self):
        print("\nLibrary books:")

        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(book.title, "-", status)


library = Library()

b1 = Book("Python Programming", "John")
b2 = Book("Machine Learning", "David")

student = Student("Alex", 101)
teacher = Teacher("Smith", 102)

library.add_book(b1)
library.add_book(b2)

library.borrow_book(student, b1)
library.borrow_book(teacher, b2)

library.display_books()

library.return_book(student, b1)

library.display_books()
