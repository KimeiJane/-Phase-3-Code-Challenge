#!/usr/bin/env python3

from book import Book
from member import Member
from library import Library

def main():
    # Create a library
    library = Library("Central Library")
    
    # Create books
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "9780061120084")
    book3 = Book("1984", "George Orwell", "9780451524935")
    book4 = Book("Animal Farm", "George Orwell", "9780451526342")
    
    # Add books to library
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)
    
    # Create members
    member1 = Member("Alice Johnson", "M001")
    member2 = Member("Bob Smith", "M002")
    member3 = Member("Carol Davis", "M003")
    
    # Add members to library
    library.add_member(member1)
    library.add_member(member2)
    library.add_member(member3)
    
    # Demonstrate borrowing
    print("=== Library Management System Demo ===\n")
    
    print("Initial library statistics:")
    stats = library.library_statistics()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    print(f"\nAvailable books: {len(library.available_books())}")
    for book in library.available_books():
        print(f"  - {book.title} by {book.author}")
    
    # Members borrow books
    print("\n=== Borrowing Books ===")
    print(f"Alice borrows '{book1.title}': {member1.borrow_book(book1)}")
    print(f"Bob borrows '{book2.title}': {member2.borrow_book(book2)}")
    print(f"Alice borrows '{book3.title}': {member1.borrow_book(book3)}")
    
    print(f"\nAlice's borrowed books: {len(member1.borrowed_books)}")
    for book in member1.borrowed_books:
        print(f"  - {book.title}")
    
    print(f"\nBob's borrowed books: {len(member2.borrowed_books)}")
    for book in member2.borrowed_books:
        print(f"  - {book.title}")
    
    # Show updated statistics
    print("\n=== Updated Statistics ===")
    stats = library.library_statistics()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # Demonstrate aggregate methods
    print(f"\nBooks by George Orwell: {len(library.books_by_author('George Orwell'))}")
    for book in library.books_by_author('George Orwell'):
        print(f"  - {book.title}")
    
    print(f"\nMost active member: {Member.most_active_member()}")
    print(f"Most popular author: {library.most_popular_author()}")
    
    # Return books
    print("\n=== Returning Books ===")
    print(f"Alice returns '{book1.title}': {member1.return_book(book1)}")
    
    print(f"\nFinal available books: {len(library.available_books())}")
    for book in library.available_books():
        print(f"  - {book.title} by {book.author}")

if __name__ == "__main__":
    main()