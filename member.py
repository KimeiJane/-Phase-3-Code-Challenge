class Member:
    all_members = []
    
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self._borrowed_books = []
        Member.all_members.append(self)
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Name must be a non-empty string")
        self._name = value
    
    @property
    def member_id(self):
        return self._member_id
    
    @member_id.setter
    def member_id(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Member ID must be a non-empty string")
        self._member_id = value
    
    @property
    def borrowed_books(self):
        return self._borrowed_books.copy()
    
    def borrow_book(self, book):
        if book.borrow(self):
            self._borrowed_books.append(book)
            return True
        return False
    
    def return_book(self, book):
        if book in self._borrowed_books and book.return_book():
            self._borrowed_books.remove(book)
            return True
        return False
    
    def books_count(self):
        return len(self._borrowed_books)
    
    @classmethod
    def find_by_name(cls, name):
        return [member for member in cls.all_members if member.name.lower() == name.lower()]
    
    @classmethod
    def most_active_member(cls):
        if not cls.all_members:
            return None
        return max(cls.all_members, key=lambda member: member.books_count())
    
    def __repr__(self):
        return f"Member('{self.name}', '{self.member_id}')"