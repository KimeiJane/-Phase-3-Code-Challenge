# Phase 3 Code Challenge - Library Management System

## Overview
This project demonstrates Python Object-Oriented Programming concepts including:
- Class creation with proper syntax
- Object relationships (one-to-many, many-to-many)
- Aggregate and association methods
- Property validation and encapsulation

## Classes

### Book
- Properties: title, author, isbn, is_available, borrower
- Methods: borrow(), return_book()
- Class methods: find_by_title(), find_by_author()
- Validation for all properties

### Member
- Properties: name, member_id, borrowed_books
- Methods: borrow_book(), return_book(), books_count()
- Class methods: find_by_name(), most_active_member()
- Validation for all properties

### Library
- Properties: name, books, members
- Methods: add_book(), add_member(), remove_book(), remove_member()
- Aggregate methods: total_books(), available_books(), borrowed_books(), etc.
- Association methods: books_by_author(), most_popular_author(), etc.

## Object Relationships
- **Book ↔ Member**: Many-to-many relationship through borrowing
- **Library → Book**: One-to-many relationship (library contains books)
- **Library → Member**: One-to-many relationship (library has members)

## Key Features
1. **Property Validation**: All setters validate input data
2. **Encapsulation**: Private attributes with public property interfaces
3. **Class Variables**: Track all instances across classes
4. **Aggregate Methods**: Calculate statistics and collections
5. **Association Methods**: Find relationships between objects

## Running the Code
```bash
# Run the demonstration
python main.py

# Run the tests
python test_library_system.py
```

## Files
- `book.py` - Book class implementation
- `member.py` - Member class implementation  
- `library.py` - Library class implementation
- `main.py` - Demonstration script
- `test_library_system.py` - Unit tests
- `README.md` - This documentation