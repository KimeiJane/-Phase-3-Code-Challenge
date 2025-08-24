from book import Book
from member import Member

class Library:
    def __init__(self, name):
        self.name = name
        self._books = []
        self._members = []
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Library name must be a non-empty string")
        self._name = value
    
    @property
    def books(self):
        return self._books.copy()
    
    @property
    def members(self):
        return self._members.copy()
    
    def add_book(self, book):
        if isinstance(book, Book) and book not in self._books:
            self._books.append(book)
            return True
        return False
    
    def add_member(self, member):
        if isinstance(member, Member) and member not in self._members:
            self._members.append(member)
            return True
        return False
    
    def remove_book(self, book):
        if book in self._books and book.is_available:
            self._books.remove(book)
            return True
        return False
    
    def remove_member(self, member):
        if member in self._members and member.books_count() == 0:
            self._members.remove(member)
            return True
        return False
    
    # Aggregate methods
    def total_books(self):
        return len(self._books)
    
    def available_books(self):
        return [book for book in self._books if book.is_available]
    
    def borrowed_books(self):
        return [book for book in self._books if not book.is_available]
    
    def total_members(self):
        return len(self._members)
    
    def active_members(self):
        return [member for member in self._members if member.books_count() > 0]
    
    # Association methods
    def books_by_author(self, author):
        return [book for book in self._books if book.author.lower() == author.lower()]
    
    def members_with_overdue_books(self):
        # Simplified - returns members with any borrowed books
        return [member for member in self._members if member.books_count() > 0]
    
    def most_popular_author(self):
        if not self._books:
            return None
        
        author_count = {}
        for book in self._books:
            author_count[book.author] = author_count.get(book.author, 0) + 1
        
        return max(author_count, key=author_count.get)
    
    def library_statistics(self):
        return {
            'total_books': self.total_books(),
            'available_books': len(self.available_books()),
            'borrowed_books': len(self.borrowed_books()),
            'total_members': self.total_members(),
            'active_members': len(self.active_members()),
            'most_popular_author': self.most_popular_author()
        }
    
    def __repr__(self):
        return f"Library('{self.name}')"