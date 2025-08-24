class Book:
    all_books = []
    
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self._is_available = True
        self._borrower = None
        Book.all_books.append(self)
    
    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Title must be a non-empty string")
        self._title = value
    
    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Author must be a non-empty string")
        self._author = value
    
    @property
    def isbn(self):
        return self._isbn
    
    @isbn.setter
    def isbn(self, value):
        if not isinstance(value, str) or len(value) != 13:
            raise ValueError("ISBN must be a 13-character string")
        self._isbn = value
    
    @property
    def is_available(self):
        return self._is_available
    
    @property
    def borrower(self):
        return self._borrower
    
    def borrow(self, member):
        if not self._is_available:
            return False
        self._is_available = False
        self._borrower = member
        return True
    
    def return_book(self):
        if self._is_available:
            return False
        self._is_available = True
        self._borrower = None
        return True
    
    @classmethod
    def find_by_title(cls, title):
        return [book for book in cls.all_books if book.title.lower() == title.lower()]
    
    @classmethod
    def find_by_author(cls, author):
        return [book for book in cls.all_books if book.author.lower() == author.lower()]
    
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', '{self.isbn}')"